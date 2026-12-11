
"""Evaluation comparative : preuves Jurideazor vs LLM seul, sans documents."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

QUESTIONS_PATH = ROOT / "eval" / "questions.json"
MISSION_PATH = ROOT / "docs" / "mission.md"
CACHE_DIR = ROOT / "data" / "cache" / "eval_raisonnement"
JSON_OUT = ROOT / "eval" / "resultats_raisonnement.json"
MD_OUT = ROOT / "eval" / "resultats_raisonnement.md"

DEFAULT_MODEL = "openai/gpt-oss-120b"
PROMPT_VERSION = "eval-raisonnement-v3"
LLM_MAX_TOKENS = 8000

COMPETENCE_QUESTIONS = {
    "CQ4": {
        "question": "Quels décrets d'application appliquent un article de la loi 90-11 ?",
        "system_id": "Q4",
    },
    "CQ5": {
        "question": "Quels articles de la loi 90-11 traitent du préavis (délai-congé) ?",
        "system_id": "Q5",
    },
    "CQ6": {
        "question": "Quels articles de la loi 90-11 renvoient à l'article 73 ?",
        "system_id": "Q6",
    },
    "CQ7": {
        "question": "L'article 87 bis de la loi 90-11 est-il en vigueur ? Sinon, quel texte l'a abrogé ?",
        "system_id": "Q7",
    },
    "CQ8": {
        "question": "Existe-t-il une version arabe relue de l'article 22 de la loi 90-11 ?",
        "system_id": "Q8",
    },
    "CQ9": {
        "question": "Quels articles de la Constitution algérienne de 2020 parlent du droit de grève ?",
        "system_id": "Q9",
    },
}

DATED_IDS = ["Q21", "Q25", "Q28"]



def load_questions() -> dict[str, dict]:
    items = json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))
    return {item["id"]: item for item in items}


def load_karim_question() -> str:
    mission = MISSION_PATH.read_text(encoding="utf-8")
    marker = "### Énoncé"

    if marker not in mission:
        raise ValueError("La section 'Énoncé' est absente de docs/mission.md")

    section = mission.split(marker, 1)[1].split(
        "### Étapes attendues", 1
    )[0]

    return section.strip()


def build_cases() -> list[dict[str, Any]]:
    questions = load_questions()

    cases = [{
        "id": "KARIM",
        "system_id": "KARIM",
        "question": load_karim_question(),
        "source": "docs/mission.md",
        "langue": "fr",
        "llm_applicable": True,
    }]

    for qid, item in COMPETENCE_QUESTIONS.items():
        cases.append({
            "id": qid,
            "system_id": item["system_id"],
            "question": item["question"],
            "source": "docs/grille_evaluation.md",
            "langue": "fr",
            "llm_applicable": qid != "CQ8",
        })

    for qid in DATED_IDS:
        if qid not in questions:
            raise ValueError(f"{qid} absent de eval/questions.json")

        item = questions[qid]

        cases.append({
            "id": qid,
            "system_id": qid,
            "question": item["question"],
            "source": "eval/questions.json",
            "langue": item.get("langue", "fr"),
            "llm_applicable": True,
        })

    return cases


def llm_prompt(question: str) -> str:
    """Ajoute le préfixe de juridiction sans le dupliquer pour KARIM."""
    prefix = "En droit du travail algérien :"
    question = question.strip()
    if question.startswith(prefix):
        return question
    return f"{prefix}\n{question}"


def cache_path(kind: str, model: str, qid: str, prompt: str) -> Path:
    digest = hashlib.sha256(
        f"{PROMPT_VERSION}|{kind}|{model}|{qid}|{prompt}".encode("utf-8")
    ).hexdigest()

    return CACHE_DIR / f"{kind}_{digest}.json"


def cached_call(kind: str, model: str, qid: str, prompt: str, fn):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    path = cache_path(kind, model, qid, prompt)

    if path.exists():
        saved = json.loads(path.read_text(encoding="utf-8"))
        return saved["result"], True

    result = fn()

    payload = {
        "kind": kind,
        "model": model,
        "question_id": qid,
        "prompt_version": PROMPT_VERSION,
        "result": result,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }

    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return result, False


def call_groq(model: str, question: str) -> dict[str, Any]:
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY introuvable. Vérifier le fichier .env "
            "à la racine du dépôt. Ne jamais mettre la clé dans Git."
        )

    from groq import Groq

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": question}],
        temperature=0,
        max_tokens=LLM_MAX_TOKENS,
    )

    choice = response.choices[0]

    return {
        "answer": choice.message.content or "",
        "finish_reason": choice.finish_reason,
    }


def is_rate_limit_error(exc: Exception) -> bool:
    """Reconnaît les erreurs de quota Groq pour arrêter les appels inutiles."""
    message = str(exc).lower()
    return (
        "ratelimiterror" in type(exc).__name__.lower()
        or "rate_limit_exceeded" in message
        or ("error code: 429" in message and "rate limit" in message)
    )


def quota_skipped_result(reason: str) -> dict[str, Any]:
    return {
        "statut": "non_execute_quota",
        "raison": reason,
        "answer": None,
        "finish_reason": None,
        "cache": False,
    }


def run(
    model: str,
    force: bool = False,
    system_only: bool = False,
    refresh_ids: set[str] | None = None,
) -> dict[str, Any]:
    # Le système passe par son véritable point d'entrée.
    # force suit l'option CLI : False réutilise le cache, True le contourne.
    from src.rag.repondre import repondre

    cases = build_cases()
    refresh_ids = refresh_ids or set()
    unknown_ids = refresh_ids - {case["id"] for case in cases}
    if unknown_ids:
        raise ValueError(
            f"Identifiants inconnus pour --refresh-id : {sorted(unknown_ids)}"
        )

    results = []
    quota_stop = False
    quota_reason = None

    for case in cases:
        row = {**case, "systeme": {}, "llm_seul": {}}

        # Après un 429, ne plus envoyer de requêtes à Groq.
        if quota_stop:
            reason = (
                "Évaluation arrêtée après une erreur de quota Groq (429). "
                "Cette question n'a pas été exécutée."
            )
            row["systeme"] = quota_skipped_result(reason)
            if not case["llm_applicable"]:
                row["llm_seul"] = {
                    **quota_skipped_result(reason),
                    "statut": "non_applicable",
                    "raison": "Question spécifique à une propriété de relecture du corpus.",
                    "documents_fournis": "AUCUN",
                }
            else:
                row["llm_seul"] = {
                    **quota_skipped_result(reason),
                    "documents_fournis": "AUCUN",
                }
            results.append(row)
            print(
                f'{case["id"]}: système={row["systeme"]["statut"]}, '
                f'LLM seul={row["llm_seul"]["statut"]} (arrêt quota)'
            )
            continue

        # 1. Véritable système Jurideazor : repondre(qid), sans cache d'évaluation.
        try:
            system_result = repondre(
                case["id"],
                model=model,
                force=force,
            )
            row["systeme"] = {
                "statut": "ok",
                "answer": system_result.get("answer"),
                "chain": system_result.get("chain"),
                "question": system_result.get("question"),
                "langue": system_result.get("langue"),
                "llm_calls": int(system_result.get("llm_calls", 0) or 0),
                "cache": bool(system_result.get("cache_hit", False)),
                "cache_hit": bool(system_result.get("cache_hit", False)),
                "cache_file": system_result.get("cache_file"),
                "discrepancies": system_result.get("discrepancies"),
            }
        except Exception as exc:
            row["systeme"] = {
                "statut": "erreur",
                "raison": f"{type(exc).__name__}: {exc}",
                "answer": None,
                "chain": None,
                "llm_calls": 0,
                "cache": False,
                "cache_hit": False,
            }
            if is_rate_limit_error(exc):
                quota_stop = True
                quota_reason = f"Quota Groq atteint pendant le système ({case['id']}): {exc}"

        # 2. LLM seul : même question, sans document. CQ8 est exclue par la grille.
        if quota_stop:
            row["llm_seul"] = (
                {
                    "statut": "non_applicable",
                    "raison": "Question spécifique à une propriété de relecture du corpus.",
                    "answer": None,
                    "finish_reason": None,
                    "cache": False,
                    "documents_fournis": "AUCUN",
                }
                if not case["llm_applicable"]
                else {
                    **quota_skipped_result(
                        "Appel ignoré : le quota Groq a été atteint pendant "
                        "l'appel système de cette question."
                    ),
                    "documents_fournis": "AUCUN",
                }
            )
        elif not case["llm_applicable"]:
            row["llm_seul"] = {
                "statut": "non_applicable",
                "raison": "Question spécifique à une propriété de relecture du corpus.",
                "answer": None,
                "finish_reason": None,
                "cache": False,
                "documents_fournis": "AUCUN",
            }
        elif system_only:
            row["llm_seul"] = {
                "statut": "non_execute",
                "raison": "Mode --system-only : aucun appel API effectué.",
                "answer": None,
                "finish_reason": None,
                "cache": False,
                "documents_fournis": "AUCUN",
            }
        else:
            prompt = llm_prompt(case["question"])
            try:
                if force or case["id"] in refresh_ids:
                    p = cache_path("llm_seul", model, case["id"], prompt)
                    if p.exists():
                        p.unlink()

                result, hit = cached_call(
                    "llm_seul",
                    model,
                    case["id"],
                    prompt,
                    lambda: call_groq(model, prompt),
                )
                row["llm_seul"] = {
                    "statut": "ok",
                    "answer": result["answer"],
                    "finish_reason": result["finish_reason"],
                    "cache": hit,
                    "documents_fournis": "AUCUN",
                    "prompt": prompt,
                }
            except Exception as exc:
                row["llm_seul"] = {
                    "statut": "erreur",
                    "raison": f"{type(exc).__name__}: {exc}",
                    "answer": None,
                    "finish_reason": None,
                    "cache": False,
                    "documents_fournis": "AUCUN",
                }
                if is_rate_limit_error(exc):
                    quota_stop = True
                    quota_reason = f"Quota Groq atteint pendant le LLM seul ({case['id']}): {exc}"

        results.append(row)
        print(
            f'{case["id"]}: système={row["systeme"]["statut"]}, '
            f'LLM seul={row["llm_seul"]["statut"]}'
        )

    expected_llm_calls = 0 if system_only else sum(
        case["llm_applicable"] for case in cases
    )
    payload = {
        "model": model,
        "prompt_version": PROMPT_VERSION,
        "date_execution": datetime.now().isoformat(timespec="seconds"),
        "nombre_questions": len(results),
        "nombre_appels_llm_attendus": expected_llm_calls,
        "nombre_appels_systeme": sum(r["systeme"].get("llm_calls", 0) for r in results),
        "nombre_cache_hits_systeme": sum(bool(r["systeme"].get("cache_hit")) for r in results),
        "nombre_appels_llm_seul": sum(
            0 if r["llm_seul"].get("cache") else 1
            for r in results if r["llm_seul"].get("statut") == "ok"
        ),
        "mode_system_only": system_only,
        "arret_quota": quota_stop,
        "raison_arret_quota": quota_reason,
        "cache": str(CACHE_DIR.relative_to(ROOT)),
        "systeme_entrypoint": "src.rag.repondre.repondre(qid, model=model, force=force)",
        "systeme_entrypoint_disponible": True,
        "note": (
            "Le système appelle directement repondre(qid) pour les 10 questions. "
            "Aucun cache externe cached_call(systeme) n'est utilisé ; le paramètre "
            "force contrôle la réutilisation du cache système. Le LLM seul reçoit "
            "la même question sans document, précédée une seule fois de "
            "'En droit du travail algérien : '. CQ8 est exclue du LLM seul "
            "conformément à docs/grille_evaluation.md. En cas de quota Groq "
            "429, l'évaluation s'arrête immédiatement et les questions "
            "restantes sont marquées non_execute_quota."
        ),
        "resultats": results,
    }

    JSON_OUT.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    write_markdown(payload)
    return payload


def write_markdown(payload: dict[str, Any]) -> None:
    lines = [
        "# Évaluation du raisonnement — Jurideazor",
        "",
        f"- Modèle LLM seul : `{payload['model']}`",
        f"- Version du prompt : `{payload['prompt_version']}`",
        f"- Date : {payload['date_execution']}",
        f"- Questions système : {payload['nombre_questions']}",
        f"- Appels LLM attendus : {payload['nombre_appels_llm_attendus']}",
        f"- Mode système uniquement : {payload['mode_system_only']}",
        "- LLM seul : aucun document fourni",
        f"- Point d'entrée système : {payload['systeme_entrypoint']}",
        "",
        "| Question | Système | LLM seul | Finish reason | Cache système | Cache LLM |",
        "|---|---|---|---|---|---|",
    ]

    for r in payload["resultats"]:
        lines.append(
            f"| {r['id']} | {r['systeme']['statut']} "
            f"| {r['llm_seul']['statut']} "
            f"| {r['llm_seul'].get('finish_reason') or '—'} "
            f"| {r['systeme'].get('cache', False)} "
            f"| {r['llm_seul'].get('cache', False)} |"
        )

    lines += ["", "## Réponses détaillées", ""]

    for r in payload["resultats"]:
        lines += [
            f"### {r['id']}",
            "",
            f"- Identifiant système : `{r['system_id']}`",
            f"- Source : `{r['source']}`",
            f"- Langue : `{r['langue']}`",
            "",
            "**Question**",
            "",
            r["question"],
            "",
            "**Système Jurideazor — réponse et preuves**",
            "",
        ]

        if r["systeme"].get("answer") is not None:
            lines.append(str(r["systeme"]["answer"]))
            lines.append("")
            lines.append("**Chaîne / preuves structurées**")
            lines.append("")
            lines.append("```json")
            lines.append(
                json.dumps(
                    r["systeme"].get("chain"),
                    ensure_ascii=False,
                    indent=2,
                )
            )
            lines.append("```")
        else:
            lines.append(
                f"Non exécuté : "
                f"{r['systeme'].get('raison', r['systeme']['statut'])}"
            )

        lines += ["", "**LLM seul — sans documents**", ""]

        if r["llm_seul"].get("answer") is not None:
            lines.append(
                f"- Finish reason : `{r['llm_seul']['finish_reason']}`"
            )
            lines.append("")
            lines.append(str(r["llm_seul"]["answer"]))
        else:
            lines.append(
                f"Non exécuté : "
                f"{r['llm_seul'].get('raison', r['llm_seul']['statut'])}"
            )

        lines.append("")

    MD_OUT.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
    )

    parser.add_argument(
        "--force",
        action="store_true",
        help="Ignorer les caches du système et du LLM seul.",
    )

    parser.add_argument(
        "--refresh-id",
        action="append",
        default=[],
        metavar="ID",
        help=(
            "Recalculer le cache du LLM seul pour cet identifiant. "
            "Peut être répété, par exemple --refresh-id KARIM."
        ),
    )

    parser.add_argument(
        "--system-only",
        action="store_true",
        help="Exécuter uniquement Jurideazor, sans appel du LLM seul.",
    )

    args = parser.parse_args()

    payload = run(
        model=args.model,
        force=args.force,
        system_only=args.system_only,
        refresh_ids=set(args.refresh_id),
    )

    print(f"\nJSON : {JSON_OUT}")
    print(f"Markdown : {MD_OUT}")
    print(f"Questions traitées : {payload['nombre_questions']}")
    print(f"Appels LLM prévus (LLM seul) : {payload['nombre_appels_llm_attendus']}")
    print(f"Appels LLM système : {payload['nombre_appels_systeme']}")


if __name__ == "__main__":
    main()

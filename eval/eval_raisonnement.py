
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
PROMPT_VERSION = "eval-raisonnement-v2"
LLM_MAX_TOKENS = 8000

COMPETENCE_QUESTIONS = {
    "CQ4": {
        "question": "Quels décrets appliquent un article de la loi 90-11 ?",
        "system_id": "Q4",
    },
    "CQ5": {
        "question": "Quels articles traitent du préavis ?",
        "system_id": "Q5",
    },
    "CQ6": {
        "question": "Quels articles renvoient à l'article 73 ?",
        "system_id": "Q6",
    },
    "CQ7": {
        "question": (
            "L'article 87 bis est-il en vigueur ? "
            "Sinon, quel texte l'a abrogé ?"
        ),
        "system_id": "Q7",
    },
    "CQ8": {
        "question": "Existe-t-il une version arabe relue de l'article 22 ?",
        "system_id": "Q8",
    },
    "CQ9": {
        "question": (
            "Quels articles de la Constitution parlent du droit de grève ?"
        ),
        "system_id": "Q9",
    },
}

DATED_IDS = ["Q21", "Q25", "Q28"]

ARTICLE_12 = "loi:90-11/art:12"
ARTICLE_22 = "loi:90-11/art:22"
ARTICLE_87_BIS = "loi:90-11/art:87 bis"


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
    return f"En droit du travail algérien : {question}"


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


def execute_system_case(case: dict[str, Any]) -> dict[str, Any]:
    """Exécute le véritable chemin de raisonnement correspondant à la question."""

    from src.reasoning.chaines import (
        chaine_karim,
        question_competence,
    )
    from src.reasoning.regles import (
        est_abroge,
        version_en_vigueur,
    )

    qid = case["id"]

    if qid == "KARIM":
        return chaine_karim()

    if qid.startswith("CQ"):
        return question_competence(case["system_id"])

    if qid == "Q21":
        return {
            "question": "Q21",
            "methode": "version_en_vigueur",
            "resultat": version_en_vigueur(
                ARTICLE_12,
                "1995-03-01",
                langue="fr",
            ),
        }

    if qid == "Q25":
        return {
            "question": "Q25",
            "methode": "version_en_vigueur",
            "resultat": version_en_vigueur(
                ARTICLE_22,
                "1996-06-01",
                langue="ar",
            ),
        }

    if qid == "Q28":
        date_reference = "2016-06-01"

        return {
            "question": "Q28",
            "date_reference": date_reference,
            "version": version_en_vigueur(
                ARTICLE_87_BIS,
                date_reference,
                langue="fr",
            ),
            "abrogation": est_abroge(
                ARTICLE_87_BIS,
                date_reference,
            ),
        }

    raise ValueError(f"Aucun chemin système défini pour {qid}")


def get_system_function():
    """Vérifie que les véritables modules de raisonnement sont importables."""

    try:
        from src.reasoning.chaines import (
            chaine_karim,
            question_competence,
        )
        from src.reasoning.regles import (
            est_abroge,
            version_en_vigueur,
        )

        functions = [
            chaine_karim,
            question_competence,
            est_abroge,
            version_en_vigueur,
        ]

        if not all(callable(fn) for fn in functions):
            return None, "Une fonction de raisonnement n'est pas disponible."

        return execute_system_case, None

    except Exception as exc:
        return None, (
            f"Import impossible: {type(exc).__name__}: {exc}"
        )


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


def run(
    model: str,
    force: bool = False,
    system_only: bool = False,
    refresh_ids: set[str] | None = None,
) -> dict[str, Any]:

    cases = build_cases()
    refresh_ids = refresh_ids or set()

    unknown_ids = refresh_ids - {case["id"] for case in cases}

    if unknown_ids:
        raise ValueError(
            f"Identifiants inconnus pour --refresh-id : {sorted(unknown_ids)}"
        )

    system_fn, system_error = get_system_function()
    results = []

    for case in cases:
        row = {
            **case,
            "systeme": {},
            "llm_seul": {},
        }

        # -------------------------------------------------
        # 1. Système Jurideazor : preuves issues du corpus
        # -------------------------------------------------

        if system_fn is None:
            row["systeme"] = {
                "statut": "indisponible",
                "raison": system_error,
                "answer": None,
                "cache": False,
            }

        else:
            try:
                system_prompt = case["question"]

                def system_request():
                    return system_fn(case)

                if force or case["id"] in refresh_ids:
                    p = cache_path(
                        "systeme",
                        model,
                        case["id"],
                        system_prompt,
                    )

                    if p.exists():
                        p.unlink()

                answer, hit = cached_call(
                    "systeme",
                    model,
                    case["id"],
                    system_prompt,
                    system_request,
                )

                row["systeme"] = {
                    "statut": "ok",
                    "answer": answer,
                    "cache": hit,
                }

            except Exception as exc:
                row["systeme"] = {
                    "statut": "erreur",
                    "raison": f"{type(exc).__name__}: {exc}",
                    "answer": None,
                    "cache": False,
                }

        # -------------------------------------------------
        # 2. LLM seul : aucun document fourni
        # -------------------------------------------------

        if not case["llm_applicable"]:
            row["llm_seul"] = {
                "statut": "non_applicable",
                "raison": (
                    "Question spécifique à la version relue du corpus."
                ),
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
                    p = cache_path(
                        "llm_seul",
                        model,
                        case["id"],
                        prompt,
                    )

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

        results.append(row)

        print(
            f'{case["id"]}: '
            f'système={row["systeme"]["statut"]}, '
            f'LLM seul={row["llm_seul"]["statut"]}'
        )

    expected_llm_calls = (
        0
        if system_only
        else sum(case["llm_applicable"] for case in cases)
    )

    payload = {
        "model": model,
        "prompt_version": PROMPT_VERSION,
        "date_execution": datetime.now().isoformat(timespec="seconds"),
        "nombre_questions": len(results),
        "nombre_appels_llm_attendus": expected_llm_calls,
        "mode_system_only": system_only,
        "cache": str(CACHE_DIR.relative_to(ROOT)),
        "systeme_entrypoint": (
            "src.reasoning.chaines.chaine_karim / "
            "question_competence ; "
            "src.reasoning.regles.version_en_vigueur / est_abroge"
        ),
        "systeme_entrypoint_disponible": system_fn is not None,
        "note": (
            "Le système Jurideazor retourne des preuves structurées "
            "issues du corpus, et non une réponse générée en langage naturel. "
            "Le LLM seul reçoit uniquement la question précédée de "
            "'En droit du travail algérien : ', sans document. "
            "CQ8 est exclue du LLM seul car elle dépend de la version "
            "relue du corpus. "
            "Q21 et Q25 utilisent les versions applicables à leurs dates. "
            "Q28 combine la recherche de version et le contrôle d'abrogation."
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
        f"- Point d'entrée système : `{payload['systeme_entrypoint']}`",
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
            "**Système Jurideazor — preuves du corpus**",
            "",
        ]

        if r["systeme"].get("answer") is not None:
            lines.append("```json")
            lines.append(
                json.dumps(
                    r["systeme"]["answer"],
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
        help="Ignorer le cache et refaire les appels",
    )

    parser.add_argument(
        "--refresh-id",
        action="append",
        default=[],
        metavar="ID",
        help=(
            "Recalculer uniquement les caches système et LLM de cet identifiant. "
            "Peut être répété, par exemple --refresh-id KARIM."
        ),
    )

    parser.add_argument(
        "--system-only",
        action="store_true",
        help="Tester uniquement le système, sans aucun appel API",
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
    print(f"Appels LLM prévus : {payload['nombre_appels_llm_attendus']}")


if __name__ == "__main__":
    main()

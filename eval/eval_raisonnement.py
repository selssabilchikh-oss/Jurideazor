
"""Évaluation comparative : système Jurideazor vs LLM seul."""

from __future__ import annotations

import argparse
import hashlib

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

# Racine du projet : doit être ajoutée avant les imports internes.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.reasoning.chaines import chaine_karim, question_competence
from src.reasoning.regles import est_abroge, version_en_vigueur


QUESTIONS_PATH = ROOT / "eval" / "questions.json"
MISSION_PATH = ROOT / "docs" / "mission.md"
CACHE_DIR = ROOT / "data" / "cache" / "eval_raisonnement"
JSON_OUT = ROOT / "eval" / "resultats_raisonnement.json"
MD_OUT = ROOT / "eval" / "resultats_raisonnement.md"

DEFAULT_MODEL = "openai/gpt-oss-120b"

# Ne pas modifier cette version : le cache LLM existant doit être conservé.
PROMPT_VERSION = "eval-raisonnement-v1"

# Questions CQ exactes depuis docs/grille_evaluation.md.
CQ_QUESTIONS = {
    "CQ4": "Quels décrets d'application appliquent un article de la loi 90-11 ?",
    "CQ5": "Quels articles de la loi 90-11 traitent du préavis (délai-congé) ?",
    "CQ6": "Quels articles de la loi 90-11 renvoient à l'article 73 ?",
    "CQ7": (
        "L'article 87 bis de la loi 90-11 est-il en vigueur ? "
        "Sinon, quel texte l'a abrogé ?"
    ),
    "CQ8": "Existe-t-il une version arabe relue de l'article 22 de la loi 90-11 ?",
    "CQ9": (
        "Quels articles de la Constitution algérienne de 2020 "
        "parlent du droit de grève ?"
    ),
}

OTHER_IDS = ["Q21", "Q25", "Q28"]

# Version distincte pour invalider uniquement le cache du système.
# Le cache LLM reste inchangé.
SYSTEM_CACHE_VERSION = "systeme-v4"


def load_questions() -> dict[str, dict]:
    """Charge les questions complémentaires depuis questions.json."""
    items = json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))
    return {item["id"]: item for item in items}


def load_karim_question() -> str:
    """Extrait l'énoncé du cas Karim depuis mission.md."""
    mission = MISSION_PATH.read_text(encoding="utf-8")
    marker = "### Énoncé"

    if marker not in mission:
        raise ValueError(
            "La section 'Énoncé' est absente de docs/mission.md"
        )

    section = mission.split(marker, 1)[1].split(
        "### Étapes attendues", 1
    )[0]

    return section.strip()


def build_cases() -> list[dict[str, Any]]:
    """Construit les 10 cas d'évaluation."""
    questions = load_questions()

    cases = [
        {
            "id": "KARIM",
            "question": load_karim_question(),
            "source": "docs/mission.md",
            "langue": "fr",
        }
    ]

    # Questions de compétence CQ4 à CQ9.
    for qid, question in CQ_QUESTIONS.items():
        cases.append({
            "id": qid,
            "question": question,
            "source": "docs/grille_evaluation.md",
            "langue": "fr",
        })

    # Questions complémentaires datées.
    for qid in OTHER_IDS:
        if qid not in questions:
            raise ValueError(
                f"{qid} absent de eval/questions.json"
            )

        item = questions[qid]

        cases.append({
            "id": qid,
            "question": item["question"],
            "source": "eval/questions.json",
            "langue": item.get("langue", "fr"),
            "date_faits": item.get("date_faits"),
            "articles_reference": item.get("articles_reference"),
            "autres_textes": item.get("autres_textes"),
        })

    return cases


def cache_path(
    kind: str,
    model: str,
    qid: str,
    prompt: str,
) -> Path:
    """Construit un nom de cache déterministe."""
    digest = hashlib.sha256(
        f"{PROMPT_VERSION}|{kind}|{model}|{qid}|{prompt}".encode(
            "utf-8"
        )
    ).hexdigest()

    return CACHE_DIR / f"{kind}_{digest}.json"


def cached_call(
    kind: str,
    model: str,
    qid: str,
    prompt: str,
    fn,
):
    """Exécute une fonction ou récupère son résultat depuis le cache."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    path = cache_path(kind, model, qid, prompt)

    if path.exists():
        saved = json.loads(path.read_text(encoding="utf-8"))

        return (
            saved["answer"],
            saved.get("metadata", {}),
            True,
        )

    result = fn()

    # LLM : fn retourne (answer, finish_reason).
    # Système : fn retourne directement la réponse.
    if kind == "llm_seul":
        answer, finish_reason = result
        metadata = {"finish_reason": finish_reason}
    else:
        answer = result
        metadata = {}

    payload = {
        "kind": kind,
        "model": model,
        "question_id": qid,
        "prompt_version": PROMPT_VERSION,
        "answer": answer,
        "metadata": metadata,
        "created_at": datetime.now().isoformat(
            timespec="seconds"
        ),
    }

    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return answer, metadata, False


def get_system_function():
    """
    Retourne une fonction qui oriente chaque question
    vers la bonne méthode d'évaluation.
    """

    def executer_systeme(case: dict):
        qid = case["id"]

        # 1. Cas pratique Karim.
        if qid == "KARIM":
            return {
                "methode": "chaine_karim",
                "resultat": chaine_karim(),
            }

        # 2. Questions de compétence CQ4 à CQ9.
        if qid.startswith("CQ") and qid[2:].isdigit():
            system_qid = f"Q{qid[2:]}"

            if system_qid not in {
                "Q4",
                "Q5",
                "Q6",
                "Q7",
                "Q8",
                "Q9",
            }:
                raise ValueError(
                    f"Question non prise en charge : {qid}"
                )

            return {
                "methode": "question_competence",
                "question_interne": system_qid,
                "resultat": question_competence(system_qid),
            }

        # 3. Questions datées : recherche de la version applicable.
        if qid in {"Q21", "Q25"}:
            articles = {
                "Q21": "loi:90-11/art:12",
                "Q25": "loi:90-11/art:22",
            }

            article_id = articles[qid]
            date_faits = case.get("date_faits")

            if not date_faits:
                raise ValueError(
                    f"Date des faits absente pour {qid}"
                )

            return {
                "methode": "version_en_vigueur",
                "article": article_id,
                "date_faits": date_faits,
                "resultat": version_en_vigueur(
                    article_id,
                    date_faits,
                    case["langue"],
                ),
            }

        # 4. Q28 : vérification de l'abrogation.
        if qid == "Q28":
            date_faits = case.get("date_faits")

            if not date_faits:
                raise ValueError(
                    "Date des faits absente pour Q28"
                )

            return {
                "methode": "verification_abrogation",
                "article": "loi:90-11/art:87 bis",
                "date_faits": date_faits,
                "resultat": est_abroge(
                    "loi:90-11/art:87 bis",
                    date_faits,
                ),
            }

        raise ValueError(
            f"Question inconnue : {qid}"
        )

    return executer_systeme, None


def call_groq(
    model: str,
    question: str,
) -> tuple[str, str | None]:
    """Interroge le modèle LLM seul via Groq."""
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY introuvable. Ajouter la clé dans .env "
            "à la racine du dépôt; ne jamais la mettre dans Git."
        )

    from groq import Groq

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": question,
            }
        ],
        temperature=0,
        max_tokens=4000,
    )

    choice = response.choices[0]

    return (
        choice.message.content or "",
        choice.finish_reason,
    )


def load_previous_results() -> dict[str, dict]:
    """Récupère les résultats précédents pour les conserver."""
    if not JSON_OUT.exists():
        return {}

    try:
        previous = json.loads(
            JSON_OUT.read_text(encoding="utf-8")
        )

        return {
            row["id"]: row
            for row in previous.get("resultats", [])
        }

    except (json.JSONDecodeError, KeyError, TypeError):
        return {}


def run(
    model: str,
    mode: str,
    force: bool = False,
) -> dict[str, Any]:

    cases = build_cases()
    previous = load_previous_results()
    execution_date = datetime.now().isoformat(timespec="seconds")

    system_fn = None
    system_error = None

    if mode in ("system-only", "all"):
        system_fn, system_error = get_system_function()

    results = []

    for case in cases:
        qid = case["id"]

        # Déterminer la méthode utilisée pour chaque question.
        methode_systeme = {
            "Q21": "version_en_vigueur",
            "Q25": "version_en_vigueur",
            "Q28": "verification_abrogation",
        }.get(qid, "raisonnement juridique")

        # Conserver les résultats précédents.
        row = {
            **case,
            "methode_systeme": methode_systeme,
            "systeme": {
                "statut": "non_exécuté",
                "answer": None,
                "cache": False,
            },
            "llm_seul": {
                "statut": "non_exécuté",
                "answer": None,
                "cache": False,
                "documents_fournis": "AUCUN",
            },
        }

        old_row = previous.get(qid, {})

        if mode == "llm-only":
            row["systeme"] = old_row.get("systeme", row["systeme"])

        if mode == "system-only":
            row["llm_seul"] = old_row.get("llm_seul", row["llm_seul"])


        # Première étape : LLM seul.
        if mode in ("llm-only", "all"):

            # CQ8 est spécifique au corpus.
            if qid == "CQ8":
                row["llm_seul"] = {
                    "statut": "non_applicable",
                    "raison": (
                        "CQ8 concerne une version relue du corpus."
                    ),
                    "answer": None,
                    "cache": False,
                    "documents_fournis": "AUCUN",
                }

            else:
                # Conserver exactement le prompt original pour
                # préserver les clés du cache LLM existant.
                llm_prompt = case["question"]

                try:
                    if force:
                        p = cache_path(
                            "llm_seul",
                            model,
                            qid,
                            llm_prompt,
                        )

                        if p.exists():
                            p.unlink()

                    answer, metadata, hit = cached_call(
                        "llm_seul",
                        model,
                        qid,
                        llm_prompt,
                        lambda: call_groq(model, llm_prompt),
                    )

                    row["llm_seul"] = {
                        "statut": "ok",
                        "answer": answer,
                        "finish_reason": metadata.get(
                            "finish_reason"
                        ),
                        "cache": hit,
                        "documents_fournis": "AUCUN",
                    }

                except Exception as exc:
                    row["llm_seul"] = {
                        "statut": "erreur",
                        "raison": (
                            f"{type(exc).__name__}: {exc}"
                        ),
                        "answer": None,
                        "finish_reason": None,
                        "cache": False,
                        "documents_fournis": "AUCUN",
                    }

        # Deuxième étape : système Jurideazor.
        if mode in ("system-only", "all"):

            if system_fn is None:
                row["systeme"] = {
                    "statut": "indisponible",
                    "raison": system_error,
                    "answer": None,
                    "cache": False,
                }

            else:
                try:
                    # Inclure toutes les données qui influencent
                    # le résultat dans la clé du cache système.
                    system_cache_prompt = (
                        f"{SYSTEM_CACHE_VERSION}|"
                        f"{qid}|"
                        f"{case['question']}|"
                        f"{case.get('date_faits')}|"
                        f"{case.get('langue')}|"
                        f"{case.get('articles_reference')}"
                    )

                    if force:
                        p = cache_path(
                            "systeme",
                            model,
                            qid,
                            system_cache_prompt,
                        )

                        if p.exists():
                            p.unlink()

                    answer, _, hit = cached_call(
                        "systeme",
                        model,
                        qid,
                        system_cache_prompt,
                        lambda: system_fn(case),
                    )

                    row["systeme"] = {
                        "statut": "ok",
                        "answer": answer,
                        "cache": hit,
                    }

                except Exception as exc:
                    row["systeme"] = {
                        "statut": "erreur",
                        "raison": (
                            f"{type(exc).__name__}: {exc}"
                        ),
                        "answer": None,
                        "cache": False,
                    }

        for key, should_execute in (
            ("systeme", mode in ("system-only", "all")),
            ("llm_seul", mode in ("llm-only", "all")),
        ):
            if should_execute:
                row[key]["execution"] = {
                    "processed_this_run": True,
                    "execution_date": execution_date,
                    "execution_mode": mode,
                }
            else:
                old_execution = old_row.get(key, {}).get("execution", {})
                row[key]["execution"] = {
                    "processed_this_run": False,
                    "source_execution_date": old_execution.get(
                        "execution_date",
                        old_execution.get("source_execution_date"),
                    ),
                    "source_execution_mode": old_execution.get(
                        "execution_mode",
                        old_execution.get("source_execution_mode"),
                    ),
                    "historical_provenance_unknown": not bool(old_execution),
                }

        results.append(row)


        print(
            f"{qid}: "
            f"système={row['systeme']['statut']}, "
            f"LLM seul={row['llm_seul']['statut']}"
        )

    payload = {
        "model": model,
        "prompt_version": PROMPT_VERSION,
        "system_cache_version": SYSTEM_CACHE_VERSION,
        "mode_derniere_execution": mode,
        "date_execution": datetime.now().isoformat(
            timespec="seconds"
        ),
        "nombre_questions": len(results),

        "nombre_questions_systeme": sum(
            1
            for r in results
            if r["systeme"]["statut"] == "ok"
        ),
        "nombre_questions_llm": sum(
            1
            for r in results
            if r["llm_seul"]["statut"] == "ok"
        ),
        "nombre_questions_systeme_traitees_cette_execution": sum(
            1
            for r in results
            if r["systeme"].get("execution", {}).get(
                "processed_this_run", False
            )
        ),
        "nombre_questions_llm_traitees_cette_execution": sum(
            1
            for r in results
            if r["llm_seul"].get("execution", {}).get(
                "processed_this_run", False
            )
        ),
        "cache": str(CACHE_DIR.relative_to(ROOT)),
        "systeme_entrypoint": (
            "chaine_karim() / question_competence() / "
            "version_en_vigueur() / est_abroge()"
        ),
        "systeme_entrypoint_charge_pour_cette_execution": (
            system_fn is not None
        ),


        "note": (
            "Le LLM seul reçoit uniquement la question originale, "
            "sans document. CQ8 est exclue du LLM seul. "
            "KARIM utilise chaine_karim(), CQ4-CQ9 utilisent "
            "question_competence(), Q21 et Q25 utilisent "
            "version_en_vigueur(), et Q28 utilise est_abroge(). "
            "Les résultats LLM précédents sont conservés."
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
    """Génère le rapport Markdown."""
    lines = [
        "# Évaluation du raisonnement — Jurideazor",
        "",
        f"- Modèle LLM seul : `{payload['model']}`",
        f"- Version du prompt : `{payload['prompt_version']}`",
        f"- Version du cache système : `{payload.get('system_cache_version', '')}`",
        (
            "- Dernière exécution : "
            f"`{payload['mode_derniere_execution']}`"
        ),
        f"- Date : {payload['date_execution']}",
        f"- Questions : {payload['nombre_questions']}",
        (
            "- Questions système exécutées avec succès : "
            f"{payload['nombre_questions_systeme']}"
        ),
        (
            "- Questions LLM exécutées avec succès : "
            f"{payload['nombre_questions_llm']}"
        ),
        (
            "- Questions système traitées pendant cette exécution : "
            f"{payload['nombre_questions_systeme_traitees_cette_execution']}"
        ),
        (
            "- Questions LLM traitées pendant cette exécution : "
            f"{payload['nombre_questions_llm_traitees_cette_execution']}"
        ),
        "- LLM seul : aucun document fourni",
        (
            "- Point d'entrée système : "
            f"`{payload['systeme_entrypoint']}`"
        ),
        (
            "- Point d'entrée système chargé pour cette exécution : "
            f"{payload['systeme_entrypoint_charge_pour_cette_execution']}"
        ),
        "",
        (
            "| Question | Langue | Méthode système | "
            "Système | LLM seul | Finish reason |"
        ),
        "|---|---|---|---|---|---|",
    ]
    for r in payload["resultats"]:
        lines.append(
            f"| {r['id']} "
            f"| {r['langue']} "
            f"| {r['methode_systeme']} "
            f"| {r['systeme']['statut']} "
            f"| {r['llm_seul']['statut']} "
            f"| {r['llm_seul'].get('finish_reason', '')} |"
        )

    lines += [
        "",
        "## Réponses détaillées",
        "",
    ]

    for r in payload["resultats"]:
        lines += [
            f"### {r['id']}",
            "",
            f"**Langue :** {r['langue']}",
            "",
            (
                "**Méthode système :** "
                f"{r['methode_systeme']}"
            ),
            "",
            "**Question**",
            "",
            r["question"],
            "",
            "**Système Jurideazor**",
            "",
        ]

        if r["systeme"].get("answer") is not None:
            lines.append("```text")

            answer = r["systeme"]["answer"]

            lines.append(
                json.dumps(
                    answer,
                    ensure_ascii=False,
                    indent=2,
                )
                if isinstance(answer, (dict, list))
                else str(answer)
            )

            lines.append("```")

        else:
            lines.append(
                "Non exécuté : "
                f"{r['systeme'].get('raison', r['systeme']['statut'])}"
            )

        lines += [
            "",
            "**LLM seul — sans documents**",
            "",
        ]

        if r["llm_seul"].get("answer") is not None:
            lines.append(str(r["llm_seul"]["answer"]))
            lines.append("")

            lines.append(
                "Finish reason : "
                f"`{r['llm_seul'].get('finish_reason')}`"
            )

        else:
            lines.append(
                "Non exécuté : "
                f"{r['llm_seul'].get('raison', r['llm_seul']['statut'])}"
            )

        lines.append("")

    clean_lines = [
        line.rstrip()
        for line in lines
    ]

    MD_OUT.write_text(
        "\n".join(clean_lines) + "\n",
        encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser(
        description=__doc__
    )

    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
    )

    parser.add_argument(
        "--mode",
        choices=[
            "llm-only",
            "system-only",
            "all",
        ],
        default="llm-only",
        help="Étape à exécuter.",
    )

    parser.add_argument(
        "--force",
        action="store_true",
        help="Ignorer le cache et refaire les appels.",
    )

    args = parser.parse_args()

    payload = run(
        args.model,
        args.mode,
        args.force,
    )

    print(f"\nJSON : {JSON_OUT}")
    print(f"Markdown : {MD_OUT}")
    print(
        f"Questions traitées : "
        f"{payload['nombre_questions']}"
    )


if __name__ == "__main__":
    main()

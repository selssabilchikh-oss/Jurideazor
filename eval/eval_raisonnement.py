"""Evaluation comparative: système Jurideazor vs LLM seul, sans documents.

Depuis la racine du dépôt:
    python eval/eval_raisonnement.py

Le script prépare 10 évaluations (Karim + Q4-Q9 + Q21 + Q25 + Q28).
Chaque appel est mis en cache dans data/cache/eval_raisonnement/.
Le système est appelé via src.rag.repondre.repondre(question_id). Tant que cette
fonction n'existe pas, le statut système est enregistré comme indisponible.
Le LLM seul reçoit uniquement la question, sans document ni extrait du corpus.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS_PATH = ROOT / "eval" / "questions.json"
MISSION_PATH = ROOT / "docs" / "mission.md"
CACHE_DIR = ROOT / "data" / "cache" / "eval_raisonnement"
JSON_OUT = ROOT / "eval" / "resultats_raisonnement.json"
MD_OUT = ROOT / "eval" / "resultats_raisonnement.md"
DEFAULT_MODEL = "openai/gpt-oss-120b"
PROMPT_VERSION = "eval-raisonnement-v1"

TARGET_IDS = [
    "Q04", "Q05", "Q06", "Q07", "Q08", "Q09",
    "Q21", "Q25", "Q28"
]


def load_questions() -> dict[str, dict]:
    items = json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))
    return {item["id"]: item for item in items}


def load_karim_question() -> str:
    mission = MISSION_PATH.read_text(encoding="utf-8")
    marker = "### Énoncé"
    if marker not in mission:
        raise ValueError("La section 'Énoncé' est absente de docs/mission.md")
    section = mission.split(marker, 1)[1].split("### Étapes attendues", 1)[0]
    return section.strip()


def build_cases() -> list[dict[str, str]]:
    questions = load_questions()
    cases = [{
        "id": "KARIM",
        "question": load_karim_question(),
        "source": "docs/mission.md",
        "langue": "fr",
    }]
    for qid in TARGET_IDS:
        if qid not in questions:
            raise ValueError(f"{qid} absent de eval/questions.json")
        item = questions[qid]
        cases.append({
            "id": qid,
            "question": item["question"],
            "source": "eval/questions.json",
            "langue": item.get("langue", "fr"),
        })
    return cases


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
        return saved["answer"], True
    answer = fn()
    payload = {
        "kind": kind, "model": model, "question_id": qid,
        "prompt_version": PROMPT_VERSION, "answer": answer,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return answer, False


def get_system_function():
    """Importe le point d'entrée demandé, sans le remplacer par une autre chaîne."""
    try:
        module = importlib.import_module("src.rag.repondre")
        function = getattr(module, "repondre", None)
        if callable(function):
            return function, None
        return None, "src.rag.repondre.repondre(question_id) n'est pas encore définie."
    except Exception as exc:
        return None, f"Import impossible: {type(exc).__name__}: {exc}"


def call_groq(model: str, question: str) -> str:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY introuvable. Ajouter la clé dans .env à la racine "
            "du dépôt; ne jamais la mettre dans Git."
        )
    from groq import Groq
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": question}],
        temperature=0,
    )
    return response.choices[0].message.content or ""


def run(model: str, force: bool = False) -> dict[str, Any]:
    cases = build_cases()
    system_fn, system_error = get_system_function()
    results = []
    for case in cases:
        row = {**case, "systeme": {}, "llm_seul": {}}

        if system_fn is None:
            row["systeme"] = {
                "statut": "indisponible",
                "raison": system_error,
                "answer": None,
                "cache": False,
            }
        else:
            try:
                def system_request():
                    value = system_fn(case["id"])
                    return value if isinstance(value, (str, dict, list)) else str(value)
                if force:
                    p = cache_path("systeme", model, case["id"], case["question"])
                    if p.exists():
                        p.unlink()
                answer, hit = cached_call(
                    "systeme", model, case["id"], case["question"], system_request
                )
                row["systeme"] = {
                    "statut": "ok", "answer": answer, "cache": hit,
                }
            except Exception as exc:
                row["systeme"] = {
                    "statut": "erreur", "raison": f"{type(exc).__name__}: {exc}",
                    "answer": None, "cache": False,
                }

        try:
            if force:
                p = cache_path("llm_seul", model, case["id"], case["question"])
                if p.exists():
                    p.unlink()
            answer, hit = cached_call(
                "llm_seul", model, case["id"], case["question"],
                lambda: call_groq(model, case["question"]),
            )
            row["llm_seul"] = {
                "statut": "ok", "answer": answer, "cache": hit,
                "documents_fournis": "AUCUN",
            }
        except Exception as exc:
            row["llm_seul"] = {
                "statut": "erreur", "raison": f"{type(exc).__name__}: {exc}",
                "answer": None, "cache": False,
                "documents_fournis": "AUCUN",
            }
        results.append(row)
        print(f'{case["id"]}: système={row["systeme"]["statut"]}, '
              f'LLM seul={row["llm_seul"]["statut"]}')

    payload = {
        "model": model,
        "date_execution": datetime.now().isoformat(timespec="seconds"),
        "nombre_questions": len(results),
        "cache": str(CACHE_DIR.relative_to(ROOT)),
        "systeme_entrypoint": "src.rag.repondre.repondre(question_id)",
        "systeme_entrypoint_disponible": system_fn is not None,
        "note": (
            "Le LLM seul reçoit uniquement l'énoncé de la question, sans documents. "
            "Le système n'est pas remplacé par une autre chaîne si le point d'entrée "
            "repondre(question_id) est absent."
        ),
        "resultats": results,
    }
    JSON_OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
    write_markdown(payload)
    return payload


def write_markdown(payload: dict[str, Any]) -> None:
    lines = [
        "# Évaluation du raisonnement — Jurideazor", "",
        f"- Modèle LLM seul : `{payload['model']}`",
        f"- Date : {payload['date_execution']}",
        f"- Questions : {payload['nombre_questions']}",
        "- LLM seul : aucun document fourni",
        f"- Point d'entrée système : `{payload['systeme_entrypoint']}`",
        "",
        "| Question | Système | LLM seul | Cache système | Cache LLM |",
        "|---|---|---|---|---|",
    ]
    for r in payload["resultats"]:
        lines.append(
            f"| {r['id']} | {r['systeme']['statut']} | {r['llm_seul']['statut']} "
            f"| {r['systeme'].get('cache', False)} | {r['llm_seul'].get('cache', False)} |"
        )
    lines += ["", "## Réponses détaillées", ""]
    for r in payload["resultats"]:
        lines += [
            f"### {r['id']}", "",
            "**Question**", "", r["question"], "",
            "**Système Jurideazor**", "",
        ]
        if r["systeme"].get("answer") is not None:
            lines.append("```text")
            lines.append(json.dumps(r["systeme"]["answer"], ensure_ascii=False, indent=2)
                         if isinstance(r["systeme"]["answer"], (dict, list))
                         else str(r["systeme"]["answer"]))
            lines.append("```")
        else:
            lines.append(f"Non exécuté : {r['systeme'].get('raison', r['systeme']['statut'])}")
        lines += ["", "**LLM seul — sans documents**", ""]
        if r["llm_seul"].get("answer") is not None:
            lines.append(str(r["llm_seul"]["answer"]))
        else:
            lines.append(f"Non exécuté : {r['llm_seul'].get('raison', r['llm_seul']['statut'])}")
        lines.append("")
    MD_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--force", action="store_true",
                        help="Ignorer le cache et refaire les appels")
    args = parser.parse_args()
    payload = run(args.model, args.force)
    print(f"\nJSON : {JSON_OUT}")
    print(f"Markdown : {MD_OUT}")
    print(f"Questions traitées : {payload['nombre_questions']}")


if __name__ == "__main__":
    main()

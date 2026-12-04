"""Fusionne les questions de la semaine 4 dans eval/questions.json.

Lit eval/questions.json (Q1-Q20) et eval/questions_s4/*.json (Q21-Q32),
ajoute "date_faits": null aux anciennes questions, et réécrit
eval/questions.json trié par numéro. Peut être relancé quand une nouvelle
question arrive : une question déjà présente est remplacée, pas dupliquée.

Usage : python eval/fusionner_questions.py
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
QUESTIONS = BASE / "eval" / "questions.json"
DOSSIER_S4 = BASE / "eval" / "questions_s4"
CHAMPS = ["id", "titre", "niveau", "langue", "question", "date_faits",
          "articles_reference", "autres_textes", "reponse_attendue"]


def numero(q):
    return int(re.sub(r"\D", "", q["id"]))


def main():
    questions = {f"Q{numero(q):02d}": q for q in json.loads(QUESTIONS.read_text(encoding="utf-8"))}
    for fichier in sorted(DOSSIER_S4.glob("*.json")):
        for q in json.loads(fichier.read_text(encoding="utf-8-sig")):
            questions[f"Q{numero(q):02d}"] = q
            print(f"{q['id']} <- {fichier.name}")

    sortie = []
    for q in sorted(questions.values(), key=numero):
        q.setdefault("date_faits", None)
        q.setdefault("titre", None)
        q.setdefault("autres_textes", None)
        q.setdefault("articles_reference", [])
        # ordre des champs identique pour toutes les questions, champs en plus gardés à la fin
        sortie.append({**{c: q.get(c) for c in CHAMPS}, **{k: v for k, v in q.items() if k not in CHAMPS}})

    QUESTIONS.write_text(json.dumps(sortie, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    ids = {q["id"] for q in sortie}
    manquantes = [f"Q{i:02d}" for i in range(1, 33) if f"Q{i:02d}" not in ids]
    print(f"\n{len(sortie)} questions écrites dans eval/questions.json")
    print("Manquantes :", ", ".join(manquantes) if manquantes else "aucune")


if __name__ == "__main__":
    main()

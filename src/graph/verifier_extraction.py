
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

articles_file = ROOT / "data/processed/articles.json"
relations_file = ROOT / "data/processed/relations_entites.json"

with open(articles_file, encoding="utf-8") as f:
    articles = json.load(f)

with open(relations_file, encoding="utf-8") as f:
    relations = json.load(f)

# Index des articles
index = {}

for article in articles:
    if article.get("langue", "fr") != "fr":
        continue

    key = (
        article.get("texte"),
        str(article.get("numero"))
    )

    index[key] = article.get("contenu", "")

# Afficher le contexte de chaque renvoi
print("\n========== VERIFICATION DES RENVOIS ==========\n")

for relation in relations:

    if relation["relation"] != "renvoie_a":
        continue

    source = relation["source"]
    cible = relation["cible"]

    texte_id, numero = source.split("/art:", 1)

    # Correspondance avec le nom du texte
    texte_nom = {
        "loi:90-11": "Loi 90-11",
        "ord:96-21": "Ordonnance 96-21",
        "const:2020": "Constitution",
        "loi:22-16": "Loi 22-16"
    }.get(texte_id, texte_id)

    contenu = index.get((texte_nom, numero), "")

    print(f"\n{source} -> {cible}")
    print("Contexte :")

    # Afficher les phrases contenant le mot article
    phrases = re.split(r"(?<=[.;!?])\s+", contenu)

    for phrase in phrases:
        if re.search(r"\barticles?\b", phrase, re.IGNORECASE):
            print(phrase.strip())

    print("-" * 60)

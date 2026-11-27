
"""Vérifie relations.json selon l'ontologie 1.1.

Usage :
    python src/graph/verifier_relations.py
"""

import json
import re
import sys
from datetime import date
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(__file__).resolve().parents[2]


def lire_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


ONTO = lire_json(BASE / "data/graph/ontologie.json")
TEXTES_LISTE = lire_json(BASE / "data/processed/textes.json")
ARTICLES = lire_json(BASE / "data/processed/articles.json")
RELATIONS = lire_json(BASE / "data/processed/relations.json")
ARTICLES_SOURCES = lire_json(
    BASE / "data/processed/articles_sources.json"
)

TEXTES = {t["id"]: t for t in TEXTES_LISTE}

RE_TEXTE = re.compile(ONTO["classes"]["Texte"]["id"])
RE_ARTICLE = re.compile(ONTO["classes"]["Article"]["id"])

# Construire les identifiants des articles existants
ARTICLES_IDS = set()
ARTICLE_TEXTE = {}

for a in ARTICLES:
    nom_texte = a.get("texte")
    texte_id = ONTO["textes_articles"].get(nom_texte)

    if texte_id and a.get("numero") is not None:
        article_id = f"{texte_id}/art:{a['numero']}"
        ARTICLES_IDS.add(article_id)
        ARTICLE_TEXTE[article_id] = texte_id


# Ajouter les articles de l'ordonnance 96-21
ORDONNANCE_96 = lire_json(
    BASE / "data/processed/ordonnance_96_21_ar.json"
)

for a in ORDONNANCE_96:
    if a.get("numero") is not None:
        article_id = f"ord:96-21/art:{a['numero']}"
        ARTICLES_IDS.add(article_id)
        ARTICLE_TEXTE[article_id] = "ord:96-21"


# Ajouter les articles sources des autres textes
for a in ARTICLES_SOURCES:
    article_id = a.get("id")

    if article_id and RE_ARTICLE.fullmatch(article_id):
        ARTICLES_IDS.add(article_id)
        ARTICLE_TEXTE[article_id] = article_id.split("/art:", 1)[0]


erreurs = []


def classe(id_):
    if not isinstance(id_, str):
        return None
    if RE_ARTICLE.fullmatch(id_):
        return "Article"
    if RE_TEXTE.fullmatch(id_):
        return "Texte"
    return None


def texte_de(id_):
    return id_.split("/art:", 1)[0]


def noeud_existe(id_, classe_id):
    if classe_id == "Texte":
        return id_ in TEXTES
    if classe_id == "Article":
        return id_ in ARTICLES_IDS
    return False


def date_valide(valeur):
    try:
        return date.fromisoformat(valeur).isoformat() == valeur
    except (ValueError, TypeError):
        return False


# Vérification des relations
for i, r in enumerate(RELATIONS, 1):
    if not isinstance(r, dict):
        erreurs.append(f"relation {i} : format invalide")
        continue

    source = r.get("source")
    relation = r.get("relation")
    cible = r.get("cible")

    ou = f"relation {i} ({source} —{relation}→ {cible})"

    regle = ONTO["relations"].get(relation)

    if not regle:
        erreurs.append(f"{ou} : relation inconnue")
        continue

    # Champs obligatoires selon l'ontologie
    champs = ["source", "relation", "cible"] + regle.get("attributs", [])

    for champ in champs:
        if r.get(champ) is None or r.get(champ) == "":
            erreurs.append(f"{ou} : champ manquant ou vide : {champ}")

    c_src = classe(source)
    c_cib = classe(cible)

    if c_src not in regle["de"]:
        erreurs.append(
            f"{ou} : classe source attendue {regle['de']}, trouvée {c_src}"
        )

    if c_cib not in regle["vers"]:
        erreurs.append(
            f"{ou} : classe cible attendue {regle['vers']}, trouvée {c_cib}"
        )

    # Vérifier l'existence réelle des noeuds
    if c_src and not noeud_existe(source, c_src):
        erreurs.append(f"{ou} : source inexistante dans les données")

    if c_cib and not noeud_existe(cible, c_cib):
        erreurs.append(f"{ou} : cible inexistante dans les données")

    # Date au format AAAA-MM-JJ et date réelle
    if "date" in regle.get("attributs", []):
        if not date_valide(r.get("date")):
            erreurs.append(
                f"{ou} : date invalide « {r.get('date')} »"
            )

    # Une relation d'un article vers lui-même est interdite
    if c_src == "Article" and c_cib == "Article" and source == cible:
        erreurs.append(f"{ou} : relation d'un article vers lui-même")

    # Vérifier le rang des textes parents,
    # y compris pour les relations entre articles.
    if relation in ("modifie", "abroge"):

        texte_src = (
            source if c_src == "Texte"
            else texte_de(source) if c_src == "Article"
            else None
        )

        texte_cib = (
            cible if c_cib == "Texte"
            else texte_de(cible) if c_cib == "Article"
            else None
        )

        if texte_src in TEXTES and texte_cib in TEXTES:
            rang_src = TEXTES[texte_src].get("rang")
            rang_cib = TEXTES[texte_cib].get("rang")

            if rang_src is not None and rang_cib is not None:
                if rang_src > rang_cib:
                    erreurs.append(
                        f"{ou} : un texte de rang {rang_src} ne peut pas "
                        f"{relation} un texte de rang supérieur {rang_cib}"
                    )


# Détection des doublons
cles = Counter(
    (r.get("source"), r.get("relation"), r.get("cible"))
    for r in RELATIONS
    if isinstance(r, dict)
)

for (source, relation, cible), n in cles.items():
    if n > 1:
        erreurs.append(
            f"doublon : {source} —{relation}→ {cible} ({n} fois)"
        )


# Chaque article abrogé doit recevoir une relation « abroge »
abroges_recus = {
    r.get("cible")
    for r in RELATIONS
    if isinstance(r, dict) and r.get("relation") == "abroge"
}

for a in ARTICLES:
    if a.get("statut") == "abrogé":
        nom_texte = a.get("texte")
        texte_id = ONTO["textes_articles"].get(nom_texte)

        if texte_id:
            id_art = f"{texte_id}/art:{a.get('numero')}"

            if id_art not in abroges_recus and texte_id not in abroges_recus:
                erreurs.append(
                    f"article abrogé sans relation « abroge » : {id_art}"
                )


# Résultat
print(
    f"{len(RELATIONS)} relations : "
    + ", ".join(
        f"{k} {v}"
        for k, v in Counter(
            r.get("relation") for r in RELATIONS
        ).items()
    )
)

print(
    "Textes sources : "
    + ", ".join(sorted({
        texte_de(r["source"])
        for r in RELATIONS
        if isinstance(r, dict) and isinstance(r.get("source"), str)
    }))
)

if erreurs:
    erreurs = sorted(set(erreurs))
    print(f"\n{len(erreurs)} erreur(s) :")

    for erreur in erreurs:
        print("  -", erreur)

    sys.exit(1)

print("\nOK : relations.json respecte l'ontologie.")

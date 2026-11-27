
"""Vérifie le graphe Jurideazor selon l'ontologie 1.1."""

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(__file__).resolve().parents[2]


def lire_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


ONTO = lire_json(BASE / "data/graph/ontologie.json")
GRAPHE = lire_json(BASE / "data/graph/graphe.json")

NOEUDS = GRAPHE.get("noeuds", [])
RELATIONS = GRAPHE.get("relations", [])

CLASSES = ONTO["classes"]
REGLES = ONTO["relations"]

RE_TEXTE = re.compile(CLASSES["Texte"]["id"])
RE_ARTICLE = re.compile(CLASSES["Article"]["id"])
RE_VERSION = re.compile(CLASSES["Version"]["id"])
RE_NOTION = re.compile(CLASSES["Notion"]["id"])

erreurs = []


def classe_noeud(noeud):
    identifiant = noeud.get("id", "")
    classe = noeud.get("classe") or noeud.get("type_noeud")

    if classe in CLASSES:
        return classe

    if RE_TEXTE.fullmatch(identifiant):
        return "Texte"
    if RE_ARTICLE.fullmatch(identifiant):
        return "Article"
    if RE_VERSION.fullmatch(identifiant):
        return "Version"
    if RE_NOTION.fullmatch(identifiant):
        return "Notion"

    return None


# 1. Vérifier les noeuds
noeuds_ids = {}
compteur_classes = Counter()

for i, noeud in enumerate(NOEUDS, 1):
    if not isinstance(noeud, dict):
        erreurs.append(f"Noeud {i} : format invalide")
        continue

    identifiant = noeud.get("id")

    if not identifiant:
        erreurs.append(f"Noeud {i} : identifiant manquant")
        continue

    if identifiant in noeuds_ids:
        erreurs.append(f"Noeud dupliqué : {identifiant}")
        continue

    classe = classe_noeud(noeud)

    if classe is None:
        erreurs.append(f"{identifiant} : classe inconnue")
        continue

    noeuds_ids[identifiant] = classe
    compteur_classes[classe] += 1

    regex = {
        "Texte": RE_TEXTE,
        "Article": RE_ARTICLE,
        "Version": RE_VERSION,
        "Notion": RE_NOTION,
    }[classe]

    if not regex.fullmatch(identifiant):
        erreurs.append(
            f"{identifiant} : identifiant invalide pour {classe}"
        )

    for champ in CLASSES[classe].get("obligatoires", []):
        if noeud.get(champ) is None or noeud.get(champ) == "":
            erreurs.append(
                f"{identifiant} : champ obligatoire manquant : {champ}"
            )


# 2. Vérifier les relations
compteur_relations = Counter()
cles_relations = Counter()

for i, relation in enumerate(RELATIONS, 1):
    if not isinstance(relation, dict):
        erreurs.append(f"Relation {i} : format invalide")
        continue

    source = relation.get("source")
    cible = relation.get("cible")
    type_relation = relation.get("relation")

    regle = REGLES.get(type_relation)

    if not regle:
        erreurs.append(
            f"Relation {i} : type inconnu : {type_relation}"
        )
        continue

    compteur_relations[type_relation] += 1

    if source not in noeuds_ids:
        erreurs.append(f"Relation {i} : source inexistante : {source}")
        continue

    if cible not in noeuds_ids:
        erreurs.append(f"Relation {i} : cible inexistante : {cible}")
        continue

    classe_source = noeuds_ids[source]
    classe_cible = noeuds_ids[cible]

    if classe_source not in regle["de"]:
        erreurs.append(
            f"{source} : classe source {classe_source} invalide "
            f"pour {type_relation}"
        )

    if classe_cible not in regle["vers"]:
        erreurs.append(
            f"{cible} : classe cible {classe_cible} invalide "
            f"pour {type_relation}"
        )

    if source == cible:
        erreurs.append(
            f"Relation réflexive interdite : {source} —{type_relation}→ {cible}"
        )

    for champ in regle.get("attributs", []):
        if relation.get(champ) is None or relation.get(champ) == "":
            erreurs.append(
                f"Relation {i} : attribut obligatoire manquant : {champ}"
            )

    cles_relations[
        (source, type_relation, cible)
    ] += 1


# 3. Détecter les doublons
for cle, nombre in cles_relations.items():
    if nombre > 1:
        erreurs.append(
            f"Relation dupliquée : {cle} ({nombre} fois)"
        )


# 4. Vérifier les statistiques
stats = GRAPHE.get("statistiques", {})

if stats:
    total_noeuds = stats.get("noeuds")
    total_relations = stats.get("relations")

    if total_noeuds is not None and total_noeuds != len(NOEUDS):
        erreurs.append("Statistique du nombre de noeuds incorrecte")

    if total_relations is not None and total_relations != len(RELATIONS):
        erreurs.append("Statistique du nombre de relations incorrecte")


# 5. Résultat
print("\n========== VERIFICATION DU GRAPHE ==========")

print(f"Noeuds : {len(NOEUDS)}")
print(f"Relations : {len(RELATIONS)}")

print("\nClasses :")
for classe, nombre in sorted(compteur_classes.items()):
    print(f"  {classe}: {nombre}")

print("\nTypes de relations :")
for relation, nombre in sorted(compteur_relations.items()):
    print(f"  {relation}: {nombre}")

if erreurs:
    erreurs = sorted(set(erreurs))
    print(f"\n{len(erreurs)} erreur(s) :")

    for erreur in erreurs:
        print("  -", erreur)

    sys.exit(1)

print("\nOK : le graphe respecte les contrôles structurels de l'ontologie.")

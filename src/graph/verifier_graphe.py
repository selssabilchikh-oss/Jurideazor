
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

# Format des nouvelles versions temporelles :
# article/v:YYYY-MM-DD/langue
RE_VERSION_TEMPORELLE = re.compile(
    r"^.+/art:.+/v:[0-9]{4}-[0-9]{2}-[0-9]{2}/(fr|ar)$"
)

RE_NOTION = re.compile(CLASSES["Notion"]["id"])

erreurs = []


def classe_noeud(noeud):
    identifiant = noeud.get("id", "")
    classe = noeud.get("classe") or noeud.get("type_noeud")

    if classe in CLASSES:
        return classe

    if RE_TEXTE.fullmatch(identifiant):
        return "Texte"
    if RE_VERSION.fullmatch(identifiant):
        return "Version"
    if RE_VERSION_TEMPORELLE.fullmatch(identifiant):
        return "Version"
    if RE_ARTICLE.fullmatch(identifiant):
        return "Article"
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

    # Les versions temporelles ont leur propre format
    # et leurs propres champs obligatoires.
    version_temporelle = (
        classe == "Version"
        and noeud.get("origine") == "versions.json"
    )

    if version_temporelle:
        regex = RE_VERSION_TEMPORELLE

        champs_obligatoires = [
            "id",
            "article",
            "langue",
            "date_debut",
            "contenu",
            "texte_source",
            "origine",
        ]
    else:
        regex = {
            "Texte": RE_TEXTE,
            "Article": RE_ARTICLE,
            "Version": RE_VERSION,
            "Notion": RE_NOTION,
        }[classe]

        champs_obligatoires = CLASSES[classe].get(
            "obligatoires", []
        )

    if not regex.fullmatch(identifiant):
        erreurs.append(
            f"{identifiant} : identifiant invalide pour {classe}"
        )

    for champ in champs_obligatoires:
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
            f"Relation réflexive interdite : "
            f"{source} —{type_relation}→ {cible}"
        )

    for champ in regle.get("attributs", []):
        if relation.get(champ) is None or relation.get(champ) == "":
            erreurs.append(
                f"Relation {i} : attribut obligatoire manquant : {champ}"
            )

    cles_relations[(source, type_relation, cible)] += 1


# 2 bis. Vérifier les règles spécifiques de l'ontologie

# Règle 6 : les articles insérés (bis, ter, quater...)
# doivent appartenir à leur texte parent et recevoir une relation "ajoute".
for noeud in NOEUDS:
    if noeud.get("classe") != "Article":
        continue

    numero = noeud.get("numero", "")
    article_id = noeud.get("id", "")
    texte_parent = noeud.get("texte", "")

    if re.search(
        r"\b(bis|ter|quater|quinquies)\b|\d+-\d+",
        numero,
        re.IGNORECASE
    ):
        if not article_id.startswith(f"{texte_parent}/art:"):
            erreurs.append(
                f"Article inséré mal rattaché à son texte parent : {article_id}"
            )

        relations_ajoute = [
            r for r in RELATIONS
            if r.get("relation") == "ajoute"
            and r.get("cible") == article_id
        ]

        if not relations_ajoute:
            erreurs.append(
                f"Article inséré sans relation 'ajoute' : {article_id}"
            )


# Règle 4 : un texte ne peut pas modifier ou abroger
# un texte de rang supérieur.

noeuds_par_id = {
    noeud.get("id"): noeud
    for noeud in NOEUDS
    if isinstance(noeud, dict)
}


def obtenir_texte_parent(identifiant):
    noeud = noeuds_par_id.get(identifiant)

    if not noeud:
        return None

    if noeud.get("classe") == "Texte":
        return noeud

    if noeud.get("classe") == "Article":
        return noeuds_par_id.get(noeud.get("texte"))

    return None


for relation in RELATIONS:
    if relation.get("relation") not in ("modifie", "abroge"):
        continue

    texte_source = obtenir_texte_parent(relation.get("source"))
    texte_cible = obtenir_texte_parent(relation.get("cible"))

    if texte_source and texte_cible:
        rang_source = texte_source.get("rang")
        rang_cible = texte_cible.get("rang")

        if (
            rang_source is not None
            and rang_cible is not None
            and rang_source > rang_cible
        ):
            erreurs.append(
                f"Violation de hiérarchie juridique : "
                f"{relation.get('source')} "
                f"(rang {rang_source}) ne peut pas "
                f"{relation.get('relation')} "
                f"{relation.get('cible')} "
                f"(rang {rang_cible})"
            )


# Règle 2 : tout article abrogé doit recevoir une relation
# "abroge", directement sur lui ou sur son texte parent.

for noeud in NOEUDS:
    if (
        noeud.get("classe") == "Article"
        and "abrog" in noeud.get("statut", "").lower()
    ):
        article_id = noeud.get("id")
        texte_parent = noeud.get("texte")

        relations_abroge = [
            r for r in RELATIONS
            if r.get("relation") == "abroge"
            and r.get("cible") in (article_id, texte_parent)
        ]

        if not relations_abroge:
            erreurs.append(
                f"Article abrogé sans relation 'abroge' "
                f"sur lui ou sur son texte parent : {article_id}"
            )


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

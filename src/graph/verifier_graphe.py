"""Vérification de cohérence du graphe Jurideazor (règles de docs/ontologie.md, section 3).

Usage (racine du dépôt) :
    python src/graph/verifier_graphe.py                      # lit data/graph/graphe.json
    python src/graph/verifier_graphe.py chemin/graphe.json   # autre fichier

Format attendu du graphe (tolérant sur les noms de clés) :
    {"noeuds": [{"id": "loi:90-11", "classe": "Texte", ...}, ...],
     "relations": [{"source": "...", "relation": "abroge", "cible": "...", "date": "..."}, ...]}
    (« nodes »/« edges »/« type »/« classe » acceptés ; la classe est déduite de l'id si absente.)

Règles vérifiées :
    1. chaque relation relie deux nœuds qui existent, avec les classes autorisées ;
    2. chaque article « abrogé » reçoit au moins une relation « abroge » (sur lui ou sur son texte) ;
    3. modifie / ajoute / abroge / applique ont une date ;
    4. un texte ne modifie ni n'abroge un texte de rang supérieur (rang 1 = le plus fort) ;
    5. pas de relation d'un nœud vers lui-même.
Affiche aussi le nombre de nœuds par classe. Code de sortie : 0 si aucune erreur, 1 sinon.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ONTOLOGIE = BASE / "data/graph/ontologie.json"
GRAPHE = BASE / "data/graph/graphe.json"

RE_ARTICLE = re.compile(r"^[a-z]+:[0-9A-Za-z-]+/art:")
RE_VERSION = re.compile(r"/v:[0-9]{4}/(fr|ar)$")
RELATIONS_AVEC_DATE = {"modifie", "ajoute", "abroge", "applique"}
RELATIONS_RANG = {"modifie", "abroge"}
RE_ARTICLE_INSERE = re.compile(
    r"/art:\d+ (?:bis|ter|quater)(?: \d+)?$"
)


def classe_de(noeud):
    """Classe d'un nœud : champ explicite, sinon déduite de l'identifiant."""
    c = noeud.get("classe") or noeud.get("type_noeud") or noeud.get("label")
    if c:
        return c
    i = noeud["id"]
    if i.startswith("notion:"):
        return "Notion"
    if RE_VERSION.search(i):
        return "Version"
    if RE_ARTICLE.match(i):
        return "Article"
    return "Texte"


def texte_de(id_noeud):
    """Id du texte auquel appartient un article (« loi:90-11/art:12 » → « loi:90-11 »)."""
    return id_noeud.split("/art:")[0]


def charger(chemin):
    g = json.loads(Path(chemin).read_text(encoding="utf-8"))
    noeuds = g.get("noeuds") or g.get("nodes") or []
    relations = g.get("relations") or g.get("edges") or []
    norm = []
    for r in relations:
        norm.append({
            "source": r.get("source"), "cible": r.get("cible") or r.get("target"),
            "relation": r.get("relation") or r.get("type"), "date": r.get("date"),
        })
    return noeuds, norm


def verifier(noeuds, relations, onto):
    erreurs = []
    par_id = {n["id"]: n for n in noeuds}
    classes = {i: classe_de(n) for i, n in par_id.items()}
    rangs = {}
    for i, n in par_id.items():
        if classes[i] == "Texte":
            if n.get("rang") is not None:
                rangs[i] = int(n["rang"])
            else:
                erreurs.append(f"[texte] {i}: attribut « rang » manquant")

    # Règle 1 : nœuds existants + classes autorisées
    for r in relations:
        s, c, rel = r["source"], r["cible"], r["relation"]
        if rel not in onto["relations"]:
            erreurs.append(f"[règle 1] relation inconnue « {rel} » ({s} → {c})")
            continue
        for role, x in (("source", s), ("cible", c)):
            if x not in par_id:
                erreurs.append(f"[règle 1] {rel}: {role} inexistante « {x} »")
        if s in par_id and c in par_id:
            ok_de = onto["relations"][rel]["de"]
            ok_vers = onto["relations"][rel]["vers"]
            if classes[s] not in ok_de or classes[c] not in ok_vers:
                erreurs.append(f"[règle 1] {rel}: {classes[s]} → {classes[c]} interdit ({s} → {c})")

    # Règle 2 : article abrogé ⇒ relation abroge sur lui ou sur son texte
    abroges = {r["cible"] for r in relations if r["relation"] == "abroge"}
    for i, n in par_id.items():
        if classes[i] == "Article" and n.get("statut") == "abrogé":
            if i not in abroges and texte_de(i) not in abroges:
                erreurs.append(f"[règle 2] article abrogé sans relation « abroge » : {i}")

    # Règle 3 : date obligatoire
    for r in relations:
        if r["relation"] in RELATIONS_AVEC_DATE and not r.get("date"):
            erreurs.append(f"[règle 3] {r['relation']} sans date : {r['source']} → {r['cible']}")

    # Règle 4 : pas de modification/abrogation d'un texte de rang supérieur
    for r in relations:
        if r["relation"] in RELATIONS_RANG and r["source"] in par_id and r["cible"] in par_id:
            rs, rc = rangs.get(texte_de(r["source"])), rangs.get(texte_de(r["cible"]))
            if rs is not None and rc is not None and rs > rc:
                erreurs.append(f"[règle 4] {r['source']} (rang {rs}) {r['relation']} {r['cible']} (rang {rc})")

    # Règle 5 : pas d'auto-relation
    for r in relations:
        if r["source"] == r["cible"]:
            erreurs.append(f"[règle 5] relation d'un nœud vers lui-même : {r['source']} ({r['relation']})")
    # Règle 6 : articles insérés (bis, ter, quater...)
    for i, n in par_id.items():
        if classes[i] != "Article" or not RE_ARTICLE_INSERE.search(i):
            continue

        texte_parent = texte_de(i)

        # L'article inséré doit appartenir au texte indiqué dans son ID
        if n.get("texte") != texte_parent:
            erreurs.append(
                f"[règle 6] article inséré mal rattaché au texte "
                f"{texte_parent} : {i} (texte={n.get('texte')})"
            )

        # Le texte qui insère l'article doit avoir une relation "ajoute" vers lui
        if not any(
            r["relation"] == "ajoute"
            and r["cible"] == i
            and r["source"] in par_id
            and classes[r["source"]] == "Texte"
            and r["source"] != texte_parent
            for r in relations
        ):
            erreurs.append(
                f"[règle 6] article inséré sans relation « ajoute » depuis un Texte : {i}"
            )
    return erreurs, Counter(classes.values()), Counter(r["relation"] for r in relations)


def main():
    chemin = Path(sys.argv[1]) if len(sys.argv) > 1 else GRAPHE
    if not chemin.exists():
        print(f"Fichier introuvable : {chemin}\n(Le graphe de Rihab doit être sur main : data/graph/graphe.json)")
        return 1
    onto = json.loads(ONTOLOGIE.read_text(encoding="utf-8"))
    noeuds, relations = charger(chemin)
    erreurs, nb_noeuds, nb_rel = verifier(noeuds, relations, onto)

    print(f"Graphe : {chemin}")
    print("\nNœuds par classe :")
    for c in ("Texte", "Article", "Version", "Notion"):
        print(f"  {c:<8} {nb_noeuds.get(c, 0)}")
    print(f"  {'Total':<8} {sum(nb_noeuds.values())}")
    print("\nRelations par type :")
    for r in onto["relations"]:
        print(f"  {r:<10} {nb_rel.get(r, 0)}")
    print(f"  {'Total':<10} {sum(nb_rel.values())}")
    print(f"\n{len(erreurs)} erreur(s)")
    par_regle = defaultdict(list)
    for e in erreurs:
        par_regle[e.split("]")[0] + "]"].append(e)
    for regle, lst in sorted(par_regle.items()):
        print(f"\n{regle} : {len(lst)}")
        for e in lst[:20]:
            print("  -", e)
        if len(lst) > 20:
            print(f"  ... et {len(lst) - 20} autres")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())

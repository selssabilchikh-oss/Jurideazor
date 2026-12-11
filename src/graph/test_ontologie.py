"""Test de l'ontologie (docs/ontologie.md + data/graph/ontologie.json) sur les vraies données.

Usage (racine du dépôt) : python src/graph/test_ontologie.py
Ne modifie rien. Affiche OK / ERREUR pour chaque vérification, puis un bilan.
"""
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

BASE = Path(__file__).resolve().parents[2]
ONTO = json.loads((BASE / "data/graph/ontologie.json").read_text(encoding="utf-8-sig"))
DOC = (BASE / "docs/ontologie.md").read_text(encoding="utf-8-sig")
ARTS = json.loads((BASE / "data/processed/articles.json").read_text(encoding="utf-8-sig"))
erreurs = 0


def test(cond, msg):
    global erreurs
    print(("OK      " if cond else "ERREUR  ") + msg)
    erreurs += not cond


def ident(a):
    return f'{ONTO["textes_articles"][a["texte"]]}/art:{a["numero"]}'


# 1. Les vraies données ----------------------------------------------------------
print("\n== 1. articles.json")
textes = sorted({a["texte"] for a in ARTS})
inconnus = [t for t in textes if t not in ONTO["textes_articles"]]
test(not inconnus, f"chaque « texte » a un identifiant ({textes}) — inconnus : {inconnus or 'aucun'}")
if not inconnus:
    rx = re.compile(ONTO["classes"]["Article"]["id"])
    ids = [ident(a) for a in ARTS]
    test(all(rx.match(i) for i in ids), f"les {len(ids)} articles ont un identifiant valide")
    for langue in ("fr", "ar"):
        lot = [ident(a) for a in ARTS if a.get("langue") == langue]
        test(len(lot) == len(set(lot)), f"articles {langue} : {len(lot)} identifiants, aucun en double")
    statuts = {a.get("statut") for a in ARTS}
    test(statuts <= set(ONTO["classes"]["Article"]["valeurs"]["statut"]), f"statuts autorisés : {statuts}")
    test(any(i == "loi:90-11/art:56 bis" for i in ids), "56 bis est rattaché à la loi 90-11 (article inséré)")

# 2. Le document et le JSON disent la même chose --------------------------------
print("\n== 2. ontologie.md = ontologie.json")
test("```mermaid" in DOC, "le schéma Mermaid est présent")
for nom in ONTO["classes"]:
    test(f"class {nom}" in DOC, f"classe {nom} dans le schéma")
for rel in ONTO["relations"]:
    test(f"`{rel}`" in DOC, f"relation {rel} décrite dans le document")
test(all(f"`{n}`" in DOC for n in ONTO["notions"]), f"les {len(ONTO['notions'])} notions sont dans le document")
test(all(q in DOC for q in ONTO["questions_competence"].values()), "les questions de compétence sont dans le document")
exemples = re.findall(r"```json\n(.*?)```", DOC, re.S)
try:
    exemples = [json.loads(e) for e in exemples]
    test(len(exemples) == 2, "les 2 exemples JSON du document (textes.json, relations.json) sont valides")
except json.JSONDecodeError as e:
    test(False, f"exemple JSON invalide dans le document : {e}")
    exemples = []

# 3. Les questions de compétence : mini-graphe ----------------------------------
print("\n== 3. mini-graphe : réponses aux questions de compétence")
noeuds, aretes = {}, []
for a in ARTS:
    if a.get("langue") == "fr":
        noeuds[ident(a)] = {"classe": "Article", **a}
textes_ex = exemples[0] if exemples else []
relations_ex = exemples[1] if len(exemples) > 1 else []
for t in textes_ex:
    noeuds[t["id"]] = {"classe": "Texte", **t}
for r in relations_ex:
    noeuds.setdefault(r["source"], {"classe": "Article" if "/art:" in r["source"] else "Texte"})
    aretes.append((r["source"], r["relation"], r["cible"], r))

classes = {"Article", "Texte"}
for s, rel, c, _ in aretes:
    regle = ONTO["relations"][rel]
    test(noeuds.get(s, {}).get("classe") in regle["de"] and noeuds.get(c, {}).get("classe") in regle["vers"],
         f"{s} —{rel}→ {c} : les deux nœuds existent avec les bonnes classes")
    test(all(_.get(x) for x in regle["attributs"] if x == "date"), f"{s} —{rel}→ {c} : date présente")

q1 = sorted(c for s, rel, c, _ in aretes if s.split("/art:")[0] == "ord:97-03" and rel == "abroge")
test(q1 == ["loi:90-11/art:22"], f"Q1 (abrogés par 97-03, exemple du doc) → {q1}")
q2 = [(s, r["date"]) for s, rel, c, r in aretes if c == "loi:90-11/art:12" and rel == "modifie"]
test(q2 == [("ord:96-21/art:2", "1996-07-09")], f"Q2 (qui a modifié l'art. 12) → {q2}")
q3 = sorted((a["numero"] for a in ARTS if a.get("langue") == "fr" and "Durée du travail" in (a.get("chapitre") or "")
             and a["statut"] == "en vigueur"), key=lambda n: int(re.match(r"\d+", n).group()))
test(q3 and "22" not in q3, f"Q3 (durée du travail, en vigueur, sans les abrogés 22-26) → {q3}")
q7 = [s for s, rel, c, _ in aretes if c == "loi:90-11/art:87 bis" and rel == "abroge"]
statut_87bis = noeuds.get("loi:90-11/art:87 bis", {}).get("statut")
test(statut_87bis == "abrogé" and q7 == ["lf:2015/art:90"], f"Q7 (87 bis) → statut {statut_87bis}, abrogé par {q7}")

print(f"\n{'Tout est correct ✅' if not erreurs else f'{erreurs} erreur(s) ❌'}")
sys.exit(1 if erreurs else 0)

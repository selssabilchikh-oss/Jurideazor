"""Vérifie data/processed/relations.json avec les règles de l'ontologie (docs/ontologie.md).

Usage (racine du dépôt) :
    python src/graph/verifier_relations.py

Contrôles :
- le fichier est un JSON valide, chaque relation a source, relation, cible, date, jo ;
- les identifiants respectent les formats de data/graph/ontologie.json ;
- le type de relation existe et relie les bonnes classes (Texte / Article) ;
- la date est au format AAAA-MM-JJ ;
- le texte source existe dans data/processed/textes.json ;
- un texte ne modifie ni n'abroge un texte de rang supérieur ;
- pas de relation d'un article vers lui-même, pas de doublon ;
- chaque article « abrogé » de articles.json reçoit une relation « abroge ».
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(__file__).resolve().parents[2]
ONTO = json.loads((BASE / "data/graph/ontologie.json").read_text(encoding="utf-8"))
TEXTES = {t["id"]: t for t in json.loads((BASE / "data/processed/textes.json").read_text(encoding="utf-8"))}
RELATIONS = json.loads((BASE / "data/processed/relations.json").read_text(encoding="utf-8"))

RE_TEXTE = re.compile(ONTO["classes"]["Texte"]["id"])
RE_ARTICLE = re.compile(ONTO["classes"]["Article"]["id"])
RE_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CHAMPS = ["source", "relation", "cible", "date", "jo"]

erreurs = []


def classe(id_):
    if RE_ARTICLE.match(id_):
        return "Article"
    if RE_TEXTE.match(id_):
        return "Texte"
    return None


def texte_de(id_):
    return id_.split("/art:")[0]


for i, r in enumerate(RELATIONS, 1):
    ou = f"relation {i} ({r.get('source')} —{r.get('relation')}→ {r.get('cible')})"
    manquants = [c for c in CHAMPS if not r.get(c)]
    if manquants:
        erreurs.append(f"{ou} : champ(s) manquant(s) {manquants}")
        continue
    regle = ONTO["relations"].get(r["relation"])
    if not regle:
        erreurs.append(f"{ou} : relation inconnue")
        continue
    c_src, c_cib = classe(r["source"]), classe(r["cible"])
    if c_src not in regle["de"]:
        erreurs.append(f"{ou} : la source doit être {regle['de']} (trouvé : {c_src})")
    if c_cib not in regle["vers"]:
        erreurs.append(f"{ou} : la cible doit être {regle['vers']} (trouvé : {c_cib})")
    if not RE_DATE.match(r["date"]):
        erreurs.append(f"{ou} : date « {r['date']} » au lieu de AAAA-MM-JJ")
    t_src, t_cib = texte_de(r["source"]), texte_de(r["cible"])
    for t in (t_src, t_cib):
        if t not in TEXTES:
            erreurs.append(f"{ou} : le texte {t} n'existe pas dans textes.json")
    if t_src in TEXTES and t_cib in TEXTES and r["relation"] in ("modifie", "abroge"):
        if TEXTES[t_src]["rang"] > TEXTES[t_cib]["rang"]:
            erreurs.append(f"{ou} : un texte de rang {TEXTES[t_src]['rang']} ne peut pas {r['relation']} "
                           f"un texte de rang {TEXTES[t_cib]['rang']}")
    if r["source"] == r["cible"]:
        erreurs.append(f"{ou} : relation d'un article vers lui-même")

cles = Counter((r.get("source"), r.get("relation"), r.get("cible")) for r in RELATIONS)
erreurs += [f"doublon : {s} —{rel}→ {c} ({n} fois)" for (s, rel, c), n in cles.items() if n > 1]

# règle 2 : chaque article abrogé reçoit une relation « abroge »
abroges_recus = {r["cible"] for r in RELATIONS if r.get("relation") == "abroge"}
articles = json.loads((BASE / "data/processed/articles.json").read_text(encoding="utf-8"))
for a in articles:
    if a.get("statut") == "abrogé":
        id_art = f"{ONTO['textes_articles'].get(a.get('texte'), '?')}/art:{a.get('numero')}"
        if id_art not in abroges_recus and texte_de(id_art) not in abroges_recus:
            erreurs.append(f"article abrogé sans relation « abroge » : {id_art}")

print(f"{len(RELATIONS)} relations : " + ", ".join(f"{k} {v}" for k, v in
                                               Counter(r.get("relation") for r in RELATIONS).items()))
print("Textes sources : " + ", ".join(sorted({texte_de(r['source']) for r in RELATIONS})))
if erreurs:
    print(f"\n{len(sorted(set(erreurs)))} erreur(s) :")
    for e in sorted(set(erreurs)):
        print("  -", e)
    sys.exit(1)
print("\nOK : relations.json respecte l'ontologie.")

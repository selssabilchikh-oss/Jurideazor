"""Applique à articles.json la loi de finances pour 2015 (JO n° 78/2014) :
art. 89 → modifie l'art. 87 de la loi 90-11 ; art. 90 → abroge l'art. 87 bis.

Usage (racine du dépôt) : python src/parse/maj_loi_finances_2015.py
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
P = BASE / "data/processed/articles.json"
LF = "Loi de finances pour 2015 (JO n° 78/2014)"

arts = json.loads(P.read_text(encoding="utf-8"))
n = 0
for a in arts:
    if a.get("texte") != "Loi 90-11":
        continue
    if a.get("numero") == "87 bis":
        a["statut"] = "abrogé"
        a["abroge_par"] = f"{LF}, art. 90"
        n += 1
    elif a.get("numero") == "87":
        a["modifie_par"] = f"{LF}, art. 89"
        n += 1
P.write_text(json.dumps(arts, ensure_ascii=False, indent=2), encoding="utf-8")
print(n, "fiches mises à jour")

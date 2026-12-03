"""Corrections du texte français de la loi 90-11 dans articles.json (source WIPO Lex, version 1997).

Usage (racine du dépôt) : python src/parse/corriger_fr.py
Relançable : une correction déjà faite n'est pas refaite.

- supprime le « # » parasite laissé à la fin de certains articles par le découpage ;
- supprime 3 numéros de page de la mise en page WIPO restés au milieu d'un article ;
- ajoute une note (sans modifier le texte) quand le texte source lui-même est douteux.
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
P = BASE / "data/processed/articles.json"
EMB = BASE / "data/processed/emb.npy"

NUMEROS_DE_PAGE = {   # article : (texte fautif, texte corrigé)
    "104": ("dossiers correspondants 28 établis", "dossiers correspondants établis"),
    "117": ("comme une 30 convention", "comme une convention"),
    "152": ("de leur 36 publicité", "de leur publicité"),
}
NOTES = {
    "93 bis": "« articles 91 et 199 » : erreur du texte source (WIPO). L'édition arabe de l'ordonnance "
              "96-21 (art. 12) cite les articles 91 et 92.",
    "18": "Durée de la période d'essai : l'édition arabe originale (JO n° 17/1990) dit « ستة (06) أشهر », "
          "la traduction française du même JO (p. 490) et le texte WIPO (1997) disent « dix (10) mois ». "
          "écart de traduction présent dès 1990, aucun texte modificatif ne vise l'art. 18 : "
          "la valeur de l'original est six (6) mois (douze (12) mois pour les postes de haute qualification). "
          "Voir docs/versions.md.",
}

arts = json.loads(P.read_text(encoding="utf-8"))
diese = pages = notes = 0
for a in arts:
    if a.get("texte") != "Loi 90-11" or a.get("langue") != "fr":
        continue
    propre = re.sub(r"\s*#\s*$", "", a["contenu"]).strip()
    if propre != a["contenu"]:
        a["contenu"], diese = propre, diese + 1
    if a["numero"] in NUMEROS_DE_PAGE:
        faux, juste = NUMEROS_DE_PAGE[a["numero"]]
        if faux in a["contenu"]:
            a["contenu"], pages = a["contenu"].replace(faux, juste), pages + 1
    if a["numero"] in NOTES and a.get("note") != NOTES[a["numero"]]:
        a["note"], notes = NOTES[a["numero"]], notes + 1

restants = [a["numero"] for a in arts if a.get("langue") == "fr" and "#" in a["contenu"]]
P.write_text(json.dumps(arts, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"« # » supprimés : {diese} · numéros de page supprimés : {pages} · notes ajoutées : {notes}")
print(f"« # » restants : {restants or 'aucun'}")
if (diese or pages) and EMB.exists():
    EMB.unlink()
    print("⚠️  Texte modifié : emb.npy supprimé, à recalculer (python src/search/semantic.py).")

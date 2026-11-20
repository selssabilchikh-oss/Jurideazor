"""Découpage en articles du texte arabe de la loi 90-11 (OCR du JO n° 17/1990)
et ajout des fiches à data/processed/articles.json (langue = "ar").

Usage (racine du dépôt) :
    python src/parse/split_articles_ar.py LECTURE1.txt [LECTURE2.txt ...]
    La 1re lecture OCR est la principale ; les suivantes comblent les articles manquants.

- Tolère les erreurs d'OCR sur le mot « المادة » (الملدة, لملدة, | المادة...)
- Corrige un numéro d'article quand il casse la suite (ex. 38 entre 27 et 29 -> 28)
  et le signale dans "ocr_corrige"
- Reprend statut / abroge_par de l'article français de même numéro
- Affiche les articles manquants (à vérifier sur le PDF)
"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ARTICLES = BASE / "data/processed/articles.json"

ENTETE = re.compile(
    # début de ligne : quelques signes parasites de l'OCR (« : », « | », « ‏. »)
    # ou une lettre isolée (« ش ») avant « المادة »
    r"(?m)^[^\nء-ي]{0,6}(?:[ء-ي]\s+)?"
    r"ا?ل?م[اـلأح]{0,2}ل?ا?دة\s+([0-9٠-٩/]+|الأولى)\s*[:؛.]+")
BRUIT = re.compile(
    r"^=+ Page \d+ =+$|الجريدة\s+الرسمية|العدد\s*17|عام\s+1410|^\s*\d{1,4}\s*$|^<<")
CHAPITRE = re.compile(r"^[\s‏|.]*((?:الباب|الفصل)\.?\s+\S+)")


def nettoyer(lignes):
    garde = [l.strip() for l in lignes if l.strip() and not BRUIT.search(l.strip())]
    return re.sub(r"\s+", " ", " ".join(garde)).strip()


def numero_brut(s):
    if s == "الأولى":
        return 1
    s = s.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))
    return int(s) if s.isdigit() else None


def decouper(texte):
    fin = texte.find("حرر بالجزائر")
    if fin > 0:
        texte = texte[:fin]
    entetes = list(ENTETE.finditer(texte))
    bruts = [numero_brut(m.group(1)) for m in entetes]

    fiches, deja, prec = [], set(), 0
    chapitre = None
    for i, m in enumerate(entetes):
        n = bruts[i]
        suivant = bruts[i + 1] if i + 1 < len(bruts) else None
        corrige = False
        # numéro illisible, ou qui casse la suite alors que le suivant la confirme
        # numéro illisible (« 1/ ») juste avant un numéro lisible : c'est le précédent
        if n is None and suivant and suivant - 1 > prec and suivant - 1 not in deja:
            n, corrige = suivant - 1, True
        elif n is None or (n != prec + 1 and suivant == prec + 2) or n in deja:
            if prec + 1 not in deja:
                n, corrige = prec + 1, n != prec + 1
        if n in deja:
            continue
        # chapitre : dernier titre « الباب / الفصل » vu avant l'article
        avant = texte[entetes[i - 1].end() if i else 0:m.start()]
        for l in avant.splitlines():
            c = CHAPITRE.match(l)
            if c:
                chapitre = c.group(1)
        debut = m.end()
        stop = entetes[i + 1].start() if i + 1 < len(entetes) else len(texte)
        corps = texte[debut:stop].splitlines()
        # on ne garde pas les titres de chapitre suivants dans le contenu
        corps = [l for l in corps if not CHAPITRE.match(l)]
        fiches.append({
            "numero": str(n),
            "chapitre": chapitre,
            "contenu": nettoyer(corps),
            "ocr_corrige": f"numéro lu « {m.group(1)} »" if corrige else None,
        })
        deja.add(n)
        prec = max(prec, n)
    return fiches


if __name__ == "__main__":
    # plusieurs lectures OCR possibles : la première est la principale,
    # les suivantes complètent les articles manquants (numéro lu sans correction seulement)
    sources = [Path(s) for s in sys.argv[1:]] or [BASE / "data/processed/ar/loi_90_11_ar.txt"]
    retenues, origine = {}, {}
    for i, src in enumerate(sources):
        for f in decouper(src.read_text(encoding="utf-8")):
            n = f["numero"]
            if n in retenues or (i > 0 and f["ocr_corrige"]):
                continue
            retenues[n], origine[n] = f, src.name
    fiches = sorted(retenues.values(), key=lambda f: int(f["numero"]))

    arts = json.loads(ARTICLES.read_text(encoding="utf-8"))
    arts = [a for a in arts if not (a.get("texte") == "Loi 90-11" and a.get("langue") == "ar")]
    fr = {a["numero"]: a for a in arts if a.get("texte") == "Loi 90-11" and a.get("langue") == "fr"}

    for f in fiches:
        a_fr = fr.get(f["numero"], {})
        arts.append({
            "texte": "Loi 90-11",
            "numero": f["numero"],
            "chapitre": f["chapitre"],
            "contenu": f["contenu"],
            "version": "1990",
            "langue": "ar",
            "statut": a_fr.get("statut", "en vigueur"),
            "abroge_par": a_fr.get("abroge_par"),
            "modifie_par": a_fr.get("modifie_par"),
            "source": f"JO n° 17/1990, édition arabe (OCR : {origine[f['numero']]})",
            "ocr_corrige": f["ocr_corrige"],
        })
    ARTICLES.write_text(json.dumps(arts, ensure_ascii=False, indent=2), encoding="utf-8")

    nums = {int(f["numero"]) for f in fiches}
    manquants = [i for i in range(1, 159) if i not in nums]
    corriges = [(f["numero"], f["ocr_corrige"]) for f in fiches if f["ocr_corrige"]]
    par_source = {s.name: sum(1 for v in origine.values() if v == s.name) for s in sources}
    print(f"Articles arabes extraits : {len(fiches)} / 158")
    print(f"Par lecture OCR          : {par_source}")
    print(f"Numéros corrigés         : {corriges or 'aucun'}")
    print(f"Articles manquants       : {manquants or 'aucun'}")
    print(f"Total articles.json      : {len(arts)}")

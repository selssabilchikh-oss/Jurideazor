"""Découpage en articles de l'ordonnance 96-21 (édition arabe, JO n° 43/1996, pages 7 à 10).

Usage (racine du dépôt) :
    python src/parse/split_ordonnance_96_21_ar.py LECTURE1.txt [LECTURE2.txt ...]
    (la 1re lecture OCR est la principale, les suivantes comblent les articles manquants)

Sortie : data/processed/ordonnance_96_21_ar.json (séparé de articles.json)

Difficulté : l'ordonnance recopie les articles de la loi 90-11 qu'elle modifie
(« المادة 2 : تتمم المادة 12 … كما يأتي : "المادة 12 : …" »). Seuls les articles de
l'ordonnance (1 à 22, dans l'ordre) sont des débuts d'article ; les articles cités
restent dans le texte de l'article qui les modifie. Règles :
  - un en-tête cité commence par un guillemet (" ' ” «) : il est ignoré ;
  - un numéro n'est accepté que s'il suit le précédent (au plus 3 numéros plus loin),
    sinon c'est un article cité ou une erreur d'OCR.
"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
SORTIE = BASE / "data/processed/ordonnance_96_21_ar.json"
TEXTE, NB, SAUT_MAX = "Ordonnance 96-21", 22, 3

ENTETE = re.compile(
    r"(?m)(?:^|\|)(?P<avant>[^\n\u0621-\u064A]{0,4})"   # début de ligne, ou après un trait de colonne « | »
    r"ا?ل?\s?م[اـلأح]{0,2}ل?ا?[دذ]?\u0651?[ةه]\s+"     # « المادة » et variantes d'OCR (الماذة, الماة, المادّة)
    r"(?P<num>الأولى|\d(?:\s?\d)?)\s*[:؛+.]")           # numéro (« 2 2 » = 22), puis « : » ou « + »
GUILLEMETS = set("\"'”“«»")
BRUIT = re.compile(r"^=+ Page \d+ =+$|الجريدة\s+الرسمية|العدد\s*43|عام\s+1417|^\s*\d{1,3}\s*$")


def numero(s):
    return 1 if s == "الأولى" else int(s.replace(" ", ""))


def nettoyer(lignes):
    garde = [l.strip() for l in lignes if l.strip() and not BRUIT.search(l.strip())]
    return re.sub(r"\s+", " ", " ".join(garde)).strip()


def decouper(texte):
    """Retourne {numero: (contenu, page, suivant_trouve)}."""
    pages = [(m.start(), int(m.group(1))) for m in re.finditer(r"===== Page (\d+) =====", texte)]
    debut = re.search(r"المادة\s+الأولى", texte)
    # fin de l'ordonnance : signature, même mal lue par l'OCR, ou début de l'ordonnance 96-22
    fin = re.search(r"ح[روز]ر\s*بال?جزائر|بال?جزائر\s+في\s+23\s+صفر|اليمين\s+زروال"
                    r"|أمر\s+رقم\s+96\s*-\s*22", texte)
    texte = texte[: fin.start() if fin else len(texte)]
    depart = debut.start() if debut else 0

    entetes, prec = [], 0
    for m in ENTETE.finditer(texte, depart):
        if set(m.group("avant")) & GUILLEMETS:
            continue                                     # article de la loi 90-11 cité
        n = numero(m.group("num"))
        if prec < n <= min(prec + SAUT_MAX, NB):
            entetes.append((n, m))
            prec = n
    res = {}
    for i, (n, m) in enumerate(entetes):
        stop = entetes[i + 1][1].start() if i + 1 < len(entetes) else len(texte)
        page = max((p for pos, p in pages if pos <= m.start()), default=None)
        suivant = entetes[i + 1][0] if i + 1 < len(entetes) else None
        res[n] = (nettoyer(texte[m.end():stop].splitlines()), page,
                  suivant == n + 1 or (n == NB and suivant is None))
    return res


if __name__ == "__main__":
    sources = [Path(s) for s in sys.argv[1:]] or sorted((BASE / "data/processed/ar").glob("ordonnance_96_21_ar_v2*.txt"))
    lectures = [(s.name, decouper(s.read_text(encoding="utf-8"))) for s in sources]

    fiches = []
    for n in range(1, NB + 1):
        # on préfère une lecture où l'article suivant est aussi trouvé (contenu bien délimité)
        candidats = [(nom, r[n]) for nom, r in lectures if n in r]
        bons = [c for c in candidats if c[1][2]] or candidats
        if not bons:
            continue
        nom, (contenu, page, complet) = bons[0]
        fiches.append({
            "texte": TEXTE, "numero": str(n), "chapitre": None, "contenu": contenu,
            "version": "1996", "langue": "ar", "statut": "en vigueur",
            "source": f"JO n° 43/1996, édition arabe (OCR : {nom})", "page": page,
            "limite_incertaine": not complet,   # peut contenir le début de l'article suivant
            "relu": False, "relu_par": None, "contenu_ocr": contenu,
        })
    SORTIE.write_text(json.dumps(fiches, ensure_ascii=False, indent=2), encoding="utf-8")

    trouves = {int(f["numero"]) for f in fiches}
    par_lecture = {nom: sum(1 for f in fiches if nom in f["source"]) for nom, _ in lectures}
    print(f"Articles de l'ordonnance 96-21 extraits : {len(fiches)} / {NB}")
    print(f"Par lecture OCR    : {par_lecture}")
    print(f"Articles manquants : {[n for n in range(1, NB + 1) if n not in trouves] or 'aucun'}")
    print(f"Limite incertaine  : {[f['numero'] for f in fiches if f['limite_incertaine']] or 'aucune'}")
    print(f"Fichier            : {SORTIE.relative_to(BASE)}")

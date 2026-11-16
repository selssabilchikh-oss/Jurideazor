"""Mesure de la qualité de l'OCR par rapport à une référence saisie à la main.

Usage :
    python eval/ocr/mesure_ocr.py eval/ocr/reference_96_21.txt data/processed/ocr/ordonnance_96_21_ocr.txt

Métriques :
- CER (taux d'erreur par caractère) = distance d'édition / longueur de la référence
- Nombres : combien de nombres de la référence sont retrouvés, perdus ou ajoutés
- Articles : combien d'en-têtes d'articles (« Art. 3. », « Art. 12 bis. »...) sont retrouvés
"""
import re
import sys
from collections import Counter
from pathlib import Path


def normaliser(texte):
    """Neutralise ce qui n'est pas une erreur de lecture : espaces, pointillés, guillemets."""
    texte = re.sub(r"(\.\s*){3,}|…+", " ", texte)            # lignes de pointillés
    texte = texte.replace("’", "'").replace("‘", "'")
    texte = texte.replace("“", '"').replace("”", '"').replace("«", '"').replace("»", '"')
    return re.sub(r"\s+", " ", texte).strip()


def extrait_ocr(texte):
    """Garde seulement la partie de l'OCR qui correspond à la référence (Article 1er -> Art. 6)."""
    # « 1er » est souvent lu « ler » ou « Ier », parfois avec un point parasite
    debut = re.search(r"Article\W*[1lI]\s*er", texte)
    fin = re.search(r"Art\.\s*7\s*\.", texte)
    if not debut or not fin:
        print("Attention : début ou fin non trouvé, tout le texte OCR est utilisé.")
        return texte
    return texte[debut.start():fin.start()]


def distance_edition(a, b):
    """Distance de Levenshtein (insertions + suppressions + substitutions)."""
    precedente = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        courante = [i]
        for j, cb in enumerate(b, 1):
            courante.append(min(precedente[j] + 1,
                                courante[j - 1] + 1,
                                precedente[j - 1] + (ca != cb)))
        precedente = courante
    return precedente[-1]


def comparer_nombres(ref, ocr):
    n_ref = Counter(re.findall(r"\d+", ref))
    n_ocr = Counter(re.findall(r"\d+", ocr))
    retrouves = sum((n_ref & n_ocr).values())
    perdus = n_ref - n_ocr
    ajoutes = n_ocr - n_ref
    return sum(n_ref.values()), retrouves, perdus, ajoutes


def comparer_articles(ref, ocr):
    entetes = re.findall(r'"?(Art(?:icle)?\.?\s*\d+\s*(?:er|bis)?)\s*\.?\s*—', ref)
    # (?!\d) : « Art. 4 » ne doit pas être trouvé dans « Art. 42 »
    manquants = [e for e in entetes if not re.search(re.escape(e) + r"(?!\d)", ocr)]
    return entetes, manquants


if __name__ == "__main__":
    ref = normaliser(Path(sys.argv[1]).read_text(encoding="utf-8"))
    ocr = normaliser(extrait_ocr(Path(sys.argv[2]).read_text(encoding="utf-8")))

    d = distance_edition(ref, ocr)
    total, retrouves, perdus, ajoutes = comparer_nombres(ref, ocr)
    entetes, manquants = comparer_articles(ref, ocr)

    print(f"Caractères (référence) : {len(ref)}")
    print(f"CER                    : {d / len(ref):.2%}  ({d} erreurs)")
    print(f"Nombres retrouvés      : {retrouves}/{total}")
    print(f"  perdus  : {dict(perdus) or '-'}")
    print(f"  ajoutés : {dict(ajoutes) or '-'}")
    print(f"En-têtes d'articles    : {len(entetes) - len(manquants)}/{len(entetes)}")
    print(f"  manquants : {manquants or '-'}")
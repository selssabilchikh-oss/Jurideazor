"""Extrait le texte des PDF du Journal officiel avec PyMuPDF.

Usage :
    python src/collect/extract_text.py

- Lit tous les PDF de data/raw/pdf/.
- Écrit un fichier texte par PDF dans data/raw/txt/ (ignoré par Git), avec un
  repère "=== PAGE n ===" avant chaque page pour pouvoir citer la page source.
- Affiche un petit rapport de qualité : pages sans texte (probablement scannées,
  donc à passer en OCR), nombre de caractères, caractères suspects.
"""

import json
from pathlib import Path

import pymupdf

RACINE = Path(__file__).resolve().parents[2]
DOSSIER_PDF = RACINE / "data" / "raw" / "pdf"
DOSSIER_TXT = RACINE / "data" / "raw" / "txt"
FICHIER_RAPPORT = RACINE / "data" / "processed" / "jo_extraction.json"

SEUIL_PAGE_VIDE = 50  # moins de 50 caractères : page sans vrai texte


def extraire(chemin_pdf):
    doc = pymupdf.open(chemin_pdf)
    morceaux = []
    pages_vides = []
    for i, page in enumerate(doc, start=1):
        texte = page.get_text("text")
        if len(texte.strip()) < SEUIL_PAGE_VIDE:
            pages_vides.append(i)
        morceaux.append(f"=== PAGE {i} ===\n{texte}")
    nb_pages = len(doc)
    doc.close()

    texte_complet = "\n".join(morceaux)
    suspects = sum(texte_complet.count(c) for c in ("�", "", "Ã"))
    return texte_complet, {
        "fichier_pdf": str(chemin_pdf.relative_to(RACINE)).replace("\\", "/"),
        "nb_pages": nb_pages,
        "nb_caracteres": len(texte_complet),
        "pages_sans_texte": pages_vides,
        "caracteres_suspects": suspects,
    }


def main():
    pdfs = sorted(DOSSIER_PDF.glob("*.pdf"))
    if not pdfs:
        raise SystemExit("Aucun PDF dans data/raw/pdf/ : lancer d'abord download_jo.py")

    DOSSIER_TXT.mkdir(parents=True, exist_ok=True)
    rapport = []
    for pdf in pdfs:
        texte, info = extraire(pdf)
        sortie = DOSSIER_TXT / (pdf.stem + ".txt")
        sortie.write_text(texte, encoding="utf-8")
        info["fichier_txt"] = str(sortie.relative_to(RACINE)).replace("\\", "/")
        rapport.append(info)
        print(
            f"{pdf.name}: {info['nb_pages']} pages, {info['nb_caracteres']} caracteres, "
            f"{len(info['pages_sans_texte'])} page(s) sans texte, "
            f"{info['caracteres_suspects']} caractere(s) suspect(s)"
        )

    FICHIER_RAPPORT.parent.mkdir(parents=True, exist_ok=True)
    FICHIER_RAPPORT.write_text(json.dumps(rapport, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Rapport : {FICHIER_RAPPORT.relative_to(RACINE)}")


if __name__ == "__main__":
    main()

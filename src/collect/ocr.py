"""OCR de pages choisies d'un PDF scanné du JORADP (Tesseract)."""
import argparse
from pathlib import Path

import fitz  # PyMuPDF
import pytesseract
from PIL import Image

# Chemin de Tesseract sous Windows
TESSERACT = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
if TESSERACT.exists():
    pytesseract.pytesseract.tesseract_cmd = str(TESSERACT)


def ocr_pages(pdf_path, first, last, lang="fra", dpi=300, colonnes=False):
    """Transforme chaque page en image puis la lit avec Tesseract.
    colonnes=True : enlève l'en-tête de page et lit chaque colonne séparément."""
    doc = fitz.open(pdf_path)
    parts = []
    for num in range(first, last + 1):
        page = doc[num - 1]                      # les pages commencent à 0
        pix = page.get_pixmap(dpi=dpi)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        if colonnes:
            w, h = img.size
            haut = int(h * 0.055)                # en-tête : n° du JO + date
            morceaux = [img.crop((0, haut, w // 2, h)), img.crop((w // 2, haut, w, h))]
            if lang.startswith("ara"):            # l'arabe se lit de droite à gauche :
                morceaux.reverse()                # colonne de droite d'abord
            config = "--psm 6"                   # un bloc de texte, lu de haut en bas
        else:
            morceaux, config = [img], "--psm 3"
        text = "\n".join(pytesseract.image_to_string(m, lang=lang, config=config)
                         for m in morceaux)
        parts.append(f"===== Page {num} =====\n{text}")
    return "\n".join(parts)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("pdf")
    p.add_argument("first", type=int)
    p.add_argument("last", type=int)
    p.add_argument("--lang", default="fra")
    p.add_argument("--colonnes", action="store_true")
    p.add_argument("--out", required=True)
    a = p.parse_args()

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    texte = ocr_pages(a.pdf, a.first, a.last, a.lang, colonnes=a.colonnes)
    out.write_text(texte, encoding="utf-8")
    print(f"OK : {out}")

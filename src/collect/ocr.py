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


def trouver_gouttiere(img):
    """Abscisse de l'espace blanc entre les deux colonnes (entre 40 % et 60 % de la largeur).
    Couper au milieu exact de la page coupe parfois le début ou la fin des lignes."""
    gris = img.convert("L")
    w, h = gris.size
    bande = gris.crop((0, int(h * 0.1), w, int(h * 0.9)))
    moyennes = list(bande.resize((w, 1), Image.BOX).getdata())   # clarté moyenne par colonne de pixels
    debut, fin = int(w * 0.40), int(w * 0.60)
    max_clair = max(moyennes[debut:fin])
    blancs = [x for x in range(debut, fin) if moyennes[x] >= max_clair - 2]
    # milieu de la plus longue suite de colonnes blanches
    meilleur, courant = [], []
    for x in blancs:
        courant = courant + [x] if courant and x == courant[-1] + 1 else [x]
        if len(courant) > len(meilleur):
            meilleur = courant
    return meilleur[len(meilleur) // 2] if meilleur else w // 2


def ocr_pages(pdf_path, first, last, lang="fra", dpi=300, colonnes=False, psm=None):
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
            x = trouver_gouttiere(img)
            morceaux = [img.crop((0, haut, x, h)), img.crop((x, haut, w, h))]
            if lang.startswith("ara"):            # l'arabe se lit de droite à gauche :
                morceaux.reverse()                # colonne de droite d'abord
            config = f"--psm {psm or 6}"        # 6 : un bloc de texte, lu de haut en bas
        else:
            morceaux, config = [img], f"--psm {psm or 3}"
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
    p.add_argument("--dpi", type=int, default=300)
    p.add_argument("--psm", type=int)
    p.add_argument("--out", required=True)
    a = p.parse_args()

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    texte = ocr_pages(a.pdf, a.first, a.last, a.lang, dpi=a.dpi, colonnes=a.colonnes, psm=a.psm)
    out.write_text(texte, encoding="utf-8")
    print(f"OK : {out}")

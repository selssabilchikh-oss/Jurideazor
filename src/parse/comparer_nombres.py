"""Comparaison des nombres entre l'édition arabe et l'édition française de la loi 90-11.

Remarque de l'enseignant (semaine 3) : vérifier tous les nombres (délais, durées, taux) entre
l'arabe et le français, en comparant les deux éditions du même JO (n° 17/1990).

Ce script NE décide PAS s'il y a un écart : il prépare, pour chaque lot de relecture, la liste des
articles à vérifier à la main dans les deux PDF.
  - texte arabe : data/processed/articles.json (édition arabe 1990, relue à la main) ;
  - texte français : data/processed/articles.json (WIPO, version 1997). Ce n'est PAS l'édition
    française de 1990 : pour un article modifié après 1990, une différence peut venir de la
    modification et non d'un écart de traduction. C'est pourquoi chaque article est vérifié dans
    le PDF français du JO n° 17/1990.

Usage (racine du dépôt) :
    python src/parse/comparer_nombres.py
Sortie : docs/ecarts/lot_1.md … lot_6.md (un fichier à compléter par relectrice).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

BASE = Path(__file__).resolve().parents[2]
ARTICLES = BASE / "data/processed/articles.json"
RELATIONS = BASE / "data/processed/relations.json"
SORTIE = BASE / "docs/ecarts"
PDF_AR = "https://www.joradp.dz/FTP/jo-arabe/1990/A1990017.pdf"
PDF_FR = "https://www.joradp.dz/FTP/jo-francais/1990/F1990017.pdf"

LOTS = {1: (1, 26, "Selssabil"), 2: (27, 53, "Rihab"), 3: (54, 79, "Nada"),
        4: (80, 105, "Ikram"), 5: (106, 131, "Hadil"), 6: (132, 158, "Oum Keltoum")}

# Mots qui signalent un délai, une durée, un taux ou un montant.
MOTS_FR = r"jours?|mois|ans?\b|années?|heures?|semaines?|%|pour cent|délai|durée|préavis|essai|congés?|taux|DA\b|dinars?|âge"
MOTS_AR = r"يوما|أيام|ايام|يوم|شهرا|أشهر|اشهر|شهر|سنة|سنوات|ساعة|ساعات|أسبوع|اسبوع|%|أجل|اجل|آجال|مدة|إشعار|اشعار|تجريبية|التجريب|عطلة|نسبة|دج|سن\b"

# Numéros d'articles et de textes : ce ne sont pas des délais, on les retire avant de compter.
REF_FR = re.compile(r"(?:\barticles?|\bart\.)\s+(?:\d+(?:-\d+)?(?:\s+(?:bis|ter|quater)(?:\s+\d+)?)?"
                    r"(?:\s*(?:,|et|à|ou)\s*)?)+", re.I)
REF_AR = re.compile(r"(?:المادة|المواد|للمادة|بالمادة|المادتين|والمادة)\s+(?:\d+(?:\s*مكرر)?"
                    r"(?:\s*(?:،|,|و|الى|إلى)\s*)?)+")
NUM_TEXTE = re.compile(r"\b\d+\s*-\s*\d+\b|رقم\s+\d+|n[°º]\s*\d+", re.I)
CHIFFRES_AR = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
ALINEA = re.compile(r"\balinéas?\s+\d+|الفقرة\s+\d+", re.I)

# Nombres écrits en lettres sans chiffres à côté (« trente jours », « شهرين ») : convertis pour comparer.
LETTRES_FR = {"deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8,
              "neuf": 9, "dix": 10, "onze": 11, "douze": 12, "quinze": 15, "vingt": 20, "trente": 30,
              "quarante": 40, "cinquante": 50, "soixante": 60, "cent": 100}
LETTRES_AR = {"يومين": 2, "شهرين": 2, "سنتين": 2, "ساعتين": 2, "أسبوعين": 2, "اسبوعين": 2,
              "ثلاثة": 3, "ثلاث": 3, "أربعة": 4, "اربعة": 4, "خمسة": 5, "ستة": 6, "سبعة": 7, "ثمانية": 8,
              "تسعة": 9, "عشرة": 10, "عشر": 10, "خمسة عشر": 15, "عشرين": 20, "ثلاثين": 30, "أربعين": 40,
              "اربعين": 40, "خمسين": 50, "ستين": 60, "مائة": 100}


def lettres(t, arabe):
    """Remplace un nombre en lettres par ses chiffres, sauf s'il est déjà suivi de « (N) »."""
    table = LETTRES_AR if arabe else LETTRES_FR
    for mot in sorted(table, key=len, reverse=True):
        motif = (rf"(?<![\u0621-\u064A]){mot}(?![\u0621-\u064A])" if arabe else rf"\b{mot}\b")
        t = re.sub(motif + r"(?!\s*\(\s*\d)", f" {table[mot]} ", t, flags=0 if arabe else re.I)
    return t


def nombres(texte, arabe):
    t = texte.translate(CHIFFRES_AR)
    t = (REF_AR if arabe else REF_FR).sub(" ", t)
    t = NUM_TEXTE.sub(" ", t)
    t = ALINEA.sub(" ", t)
    t = re.sub(r"(?<=\d)[.\s](?=\d{3}\b)", "", t)          # 1.000 / 20 000 → 1000 / 20000
    t = lettres(t, arabe)
    return Counter(int(n) for n in re.findall(r"\d+", t))


def court(texte, n=160):
    texte = re.sub(r"\s+", " ", texte).strip()
    return texte if len(texte) <= n else texte[:n] + "…"


def main():
    arts = json.loads(ARTICLES.read_text(encoding="utf-8"))
    ar = {a["numero"]: a for a in arts if a.get("texte") == "Loi 90-11" and a.get("langue") == "ar"}
    fr = {a["numero"]: a for a in arts if a.get("texte") == "Loi 90-11" and a.get("langue") == "fr"}
    modifies = {}
    if RELATIONS.exists():
        for r in json.loads(RELATIONS.read_text(encoding="utf-8")):
            c = r.get("cible", "")
            if r.get("relation") in ("modifie", "abroge") and c.startswith("loi:90-11/art:"):
                modifies.setdefault(c.split("/art:")[1], []).append(
                    f"{r['relation']} {r.get('date', '')[:4]} ({r.get('source', '').split('/art:')[0]})")

    SORTIE.mkdir(parents=True, exist_ok=True)
    total = {"candidats": 0, "diff": 0}
    for lot, (debut, fin, qui) in LOTS.items():
        lignes = [
            f"# Écarts arabe / français — lot {lot} (art. {debut} à {fin}) — {qui}", "",
            "Comparaison des deux éditions du **même JO n° 17 du 25/04/1990** :",
            f"- arabe : {PDF_AR}",
            f"- français : {PDF_FR}", "",
            "Généré par `python src/parse/comparer_nombres.py`, puis **complété à la main**.", "",
            "## Comment remplir", "",
            "Pour chaque article du tableau :",
            "1. Ouvre l'article dans les deux PDF et compare **chaque nombre** (délai, durée, taux, montant, âge).",
            "2. Colonnes « Nombre AR » et « Nombre FR » : les nombres lus dans les PDF (pas dans le tableau automatique).",
            "3. Colonnes « Page AR » et « Page FR » : le numéro de page **imprimé sur le journal** (ex. 490), pas celui du PDF.",
            "4. « Écart » : `oui` si un nombre diffère entre les deux éditions de 1990, sinon `non`.",
            "5. Si oui, recopie dans « Texte arabe » et « Texte français » la phrase exacte qui contient le nombre.",
            "",
            "⚠️ Les trois premières colonnes sont seulement un **indice** pour trier : le script lit mal les nombres "
            "en lettres composés (« vingt-quatre », « التاسعة »). **Vérifie tous les articles du tableau**, même avec « non ».", "",
            "⚠️ La colonne « Nombres WIPO 1997 » vient du texte français de WIPO, qui intègre les modifications "
            "jusqu'en 1997. Pour un article marqué « Modifié après 1990 », une différence peut venir de la "
            "modification : seul le PDF français de 1990 fait foi pour la comparaison.", "",
            "## Articles à vérifier", "",
            "| Art. | Nombres arabe (relu) | Nombres WIPO 1997 | Indice automatique | Modifié après 1990 "
            "| Nombre AR | Nombre FR | Page AR | Page FR | Écart | Texte arabe | Texte français |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|",
        ]
        n_lot = 0
        for num in range(debut, fin + 1):
            a, f = ar.get(str(num)), fr.get(str(num))
            t_ar, t_fr = (a or {}).get("contenu", ""), (f or {}).get("contenu", "")
            if not (re.search(MOTS_AR, t_ar) or re.search(MOTS_FR, t_fr, re.I)):
                continue
            n_ar, n_fr = nombres(t_ar, True), nombres(t_fr, False)
            if not n_ar and not n_fr:
                continue
            diff = "**oui**" if n_ar != n_fr else "non"
            fmt = lambda c: ", ".join(str(x) for x in sorted(c.elements())) or "—"
            if not a:
                diff = "arabe absent"
            lignes.append(f"| {num} | {fmt(n_ar)} | {fmt(n_fr)} | {diff} | {'; '.join(modifies.get(str(num), [])) or 'non'} "
                          f"|  |  |  |  |  |  |  |")
            n_lot += 1
            total["diff"] += n_ar != n_fr
        total["candidats"] += n_lot
        lignes += ["", f"{n_lot} articles à vérifier.", "",
                   "Relu par : ", ""]
        (SORTIE / f"lot_{lot}.md").write_text("\n".join(lignes), encoding="utf-8")
        print(f"lot {lot} ({qui}) : {n_lot} articles à vérifier → docs/ecarts/lot_{lot}.md")
    print(f"\nTotal : {total['candidats']} articles, dont {total['diff']} avec un indice de différence "
          f"(à confirmer dans les PDF de 1990).")


if __name__ == "__main__":
    main()

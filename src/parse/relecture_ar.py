"""Relecture à la main du texte arabe de la loi 90-11 (remarque de l'enseignant :
« ne pas citer le texte arabe tant qu'il n'est pas relu »).

Usage (racine du dépôt) :
    python src/parse/relecture_ar.py decouper     # crée les 6 lots à relire
    python src/parse/relecture_ar.py verifier     # vérifie les lots, sans rien modifier
    python src/parse/relecture_ar.py fusionner    # intègre les lots relus dans articles.json
                                                  # + rapport docs/relecture_ar.md (CER de l'OCR)

Fichiers :
    data/processed/ar/relecture/lot_1.txt … lot_6.txt   (un lot par membre)
    docs/relecture_ar.md                                 (liste des articles relus et corrigés)

Dans articles.json, chaque article arabe reçoit :
    "relu": true/false, "relu_par", "contenu_ocr" (texte OCR d'origine, gardé pour le CER).
Un article arabe avec "relu": false ne doit pas être cité dans une réponse.
"""
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ARTICLES = BASE / "data/processed/articles.json"
DOSSIER = BASE / "data/processed/ar/relecture"
RAPPORT = BASE / "docs/relecture_ar.md"
EMB = BASE / "data/processed/emb.npy"
OCR_DIR = BASE / "data/processed/ar"

TEXTE = "Loi 90-11"
LOTS = {1: (1, 26), 2: (27, 53), 3: (54, 79), 4: (80, 105), 5: (106, 131), 6: (132, 158)}
RELECTRICES = {1: "Selssabil", 2: "Rihab", 3: "Nada", 4: "Ikram", 5: "Hadil", 6: "Oum Keltoum"}
A_SAISIR = "[À SAISIR]"
ENTETE = re.compile(r"^=== المادة (\d+) ===\s*$")
RELU_PAR = re.compile(r"^#\s*Relu par\s*:\s*(.*)$")
CHIFFRES_AR = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
# bruit de l'OCR qui n'existe jamais dans un texte de loi : marques de direction invisibles,
# traits de colonne « | », symboles isolés
BRUIT = re.compile(r"[\u200e\u200f\u202a-\u202e|©®\[\]{}<>~^_\\]")


# --------------------------------------------------------------------------- outils
def charger():
    return json.loads(ARTICLES.read_text(encoding="utf-8"))


def arabes(arts):
    return {int(a["numero"]): a for a in arts
            if a.get("texte") == TEXTE and a.get("langue") == "ar" and str(a["numero"]).isdigit()}


def lot_de(n):
    return next(i for i, (d, f) in LOTS.items() if d <= n <= f)


def recu(a):
    """Texte donné à la relectrice : OCR d'origine sans le bruit invisible."""
    return normaliser(BRUIT.sub(" ", a.get("contenu_ocr") or a["contenu"]))


def normaliser(t):
    t = unicodedata.normalize("NFC", t or "").translate(CHIFFRES_AR)
    return re.sub(r"\s+", " ", t).strip()


def nombres(t):
    return Counter(re.findall(r"\d+", normaliser(t)))


def distance(a, b):
    """Distance de Levenshtein (insertions + suppressions + substitutions)."""
    if len(a) < len(b):
        a, b = b, a
    prec = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cour = [i]
        for j, cb in enumerate(b, 1):
            cour.append(min(prec[j] + 1, cour[j - 1] + 1, prec[j - 1] + (ca != cb)))
        prec = cour
    return prec[-1]


def pages_ocr():
    """Page PDF de chaque article, retrouvée dans les lectures OCR (aide pour les relectrices)."""
    pages = {}
    motif = re.compile(r"(?m)^[^\nء-ي]{0,6}(?:[ء-ي]\s+)?"
                       r"ا?ل?م[اـلأح]{0,2}ل?ا?دة\s+(\d+|الأولى)\s*[:؛.]")
    for f in sorted(OCR_DIR.glob("loi_90_11_ar*.txt")):
        texte = f.read_text(encoding="utf-8")
        reperes = [(m.start(), int(m.group(1))) for m in re.finditer(r"===== Page (\d+) =====", texte)]
        for m in motif.finditer(texte):
            n = 1 if m.group(1) == "الأولى" else int(m.group(1))
            page = max((p for pos, p in reperes if pos <= m.start()), default=None)
            pages.setdefault(n, page)
    return pages


# --------------------------------------------------------------------------- découper
def decouper():
    ar = arabes(charger())
    pages = pages_ocr()
    DOSSIER.mkdir(parents=True, exist_ok=True)
    for lot, (debut, fin) in LOTS.items():
        chemin = DOSSIER / f"lot_{lot}.txt"
        if chemin.exists():
            print(f"lot_{lot}.txt existe déjà : non écrasé (supprimez-le pour le recréer)")
            continue
        manquants = [n for n in range(debut, fin + 1) if n not in ar]
        lignes = [
            f"# Relecture de la loi 90-11, édition arabe (JO n° 17/1990) — lot {lot} : articles {debut} à {fin}",
            f"# Relectrice prévue : {RELECTRICES[lot]}",
            "# PDF : data/raw/A1990017.pdf (upgrowth.dz/journal-officiel/archives/1990 → JO n° 17 → PDF عربي)",
            "#",
            "# Règles :",
            "# 1. Corriger le texte sous chaque en-tête pour qu'il soit IDENTIQUE au PDF (lettres, chiffres, ponctuation).",
            "# 2. Vérifier en priorité les CHIFFRES, surtout les nombres entre parenthèses : « ثلاث (3) سنوات ».",
            "# 3. Ne pas modifier, ajouter ou supprimer les lignes « === المادة N === ».",
            f"# 4. {A_SAISIR} = article absent de l'OCR : remplacer cette ligne par le texte recopié du PDF.",
            "# 5. Ne pas traduire et ne pas compléter avec le texte français (version de 1997, différente).",
            "# 6. Les lignes qui commencent par # sont des commentaires : elles sont ignorées.",
            "# 7. Lot terminé : écrire votre prénom après « Relu par : » ci-dessous, puis commit de ce seul fichier.",
            "#",
            f"# Articles à saisir dans ce lot : {', '.join(map(str, manquants)) or 'aucun'}",
            "#",
            "# Relu par :",
            "",
        ]
        for n in range(debut, fin + 1):
            lignes.append(f"=== المادة {n} ===")
            p = pages.get(n)
            if p is None and n not in ar:
                voisins = [pages[k] for k in (n - 1, n + 1) if k in pages]
                p = "/".join(map(str, sorted(set(voisins)))) or None
            if p:
                lignes.append(f"# page PDF : {p}")
            lignes.append(normaliser(BRUIT.sub(" ", ar[n]["contenu"])) if n in ar else A_SAISIR)
            lignes.append("")
        chemin.write_text("\n".join(lignes), encoding="utf-8")
        print(f"lot_{lot}.txt : articles {debut}-{fin} ({fin - debut + 1} articles, "
              f"{len(manquants)} à saisir) → {RELECTRICES[lot]}")


# --------------------------------------------------------------------------- lire / vérifier
def lire_lot(lot):
    """Retourne (relu_par, {numero: texte}, erreurs, avertissements)."""
    chemin = DOSSIER / f"lot_{lot}.txt"
    if not chemin.exists():
        return None, {}, [f"fichier {chemin.name} absent"], []
    debut, fin = LOTS[lot]
    relu_par, textes, ordre, courant = "", {}, [], None
    erreurs, avert = [], []
    for i, ligne in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1):
        ligne = ligne.replace("﻿", "")
        m = RELU_PAR.match(ligne.strip())
        if m:
            relu_par = m.group(1).strip()
            continue
        if ligne.lstrip().startswith("#"):
            continue
        m = ENTETE.match(ligne.strip())
        if m:
            courant = int(m.group(1))
            if courant in textes:
                erreurs.append(f"ligne {i} : en-tête de l'article {courant} en double")
            textes[courant] = []
            ordre.append(courant)
            continue
        if "المادة" in ligne and "===" in ligne:
            erreurs.append(f"ligne {i} : en-tête mal écrit : « {ligne.strip()} »")
            continue
        if ligne.strip():
            if courant is None:
                erreurs.append(f"ligne {i} : texte avant le premier en-tête")
            else:
                textes[courant].append(ligne.strip())
    textes = {n: normaliser(" ".join(l)) for n, l in textes.items()}

    attendus = set(range(debut, fin + 1))
    if set(textes) - attendus:
        erreurs.append(f"articles hors du lot : {sorted(set(textes) - attendus)}")
    if attendus - set(textes):
        erreurs.append(f"en-têtes supprimés : {sorted(attendus - set(textes))}")
    if ordre != sorted(ordre):
        erreurs.append("les articles ne sont plus dans l'ordre")
    for n in sorted(textes) if relu_par else []:   # le contenu n'est vérifié qu'une fois le lot relu
        t = textes[n]
        if not t:
            erreurs.append(f"article {n} : texte vide")
        elif A_SAISIR in t:
            erreurs.append(f"article {n} : encore marqué {A_SAISIR}")
        else:
            if re.search(r"[A-Za-zÀ-ÿ]", t):
                avert.append(f"article {n} : lettres latines « {''.join(re.findall(r'[A-Za-zÀ-ÿ]+', t)[:3])} »")
            if BRUIT.search(t):
                avert.append(f"article {n} : caractères parasites de l'OCR « {' '.join(sorted(set(BRUIT.findall(t))))} »")
    return relu_par, textes, erreurs, avert


def verifier(afficher=True):
    ar = arabes(charger())
    bilan = {}
    for lot in LOTS:
        relu_par, textes, erreurs, avert = lire_lot(lot)
        inchanges = [n for n, t in textes.items() if n in ar and recu(ar[n]) == t]
        bilan[lot] = (relu_par, textes, erreurs, avert)
        if afficher:
            etat = "ERREURS" if erreurs else ("relu" if relu_par else "pas encore relu (« Relu par » vide)")
            print(f"\n== lot {lot} ({RELECTRICES[lot]}) : {etat}" + (f" — par {relu_par}" if relu_par else ""))
            for e in erreurs:
                print("   ❌", e)
            for a in avert:
                print("   ⚠️ ", a)
            if relu_par and not erreurs:
                print(f"   {len(textes)} articles, {len(textes) - len(inchanges)} modifiés, "
                      f"{len(inchanges)} inchangés")
    return bilan


# --------------------------------------------------------------------------- fusionner
def fusionner():
    arts = charger()
    ar = arabes(arts)
    fr = {a["numero"]: a for a in arts if a.get("texte") == TEXTE and a.get("langue") == "fr"}
    bilan = verifier(afficher=True)
    change = False

    for lot, (relu_par, textes, erreurs, _) in bilan.items():
        if erreurs or not relu_par:
            continue
        for n, t in textes.items():
            if n in ar:
                a = ar[n]
                a.setdefault("contenu_ocr", a["contenu"])
                if a["contenu"] != t or not a.get("relu"):
                    change = change or a["contenu"] != t
                    a["contenu"], a["relu"], a["relu_par"] = t, True, relu_par
            else:
                a_fr = fr.get(str(n), {})
                precedent = ar.get(n - 1, {})
                ar[n] = {
                    "texte": TEXTE, "numero": str(n), "chapitre": precedent.get("chapitre"),
                    "contenu": t, "version": "1990", "langue": "ar",
                    "statut": a_fr.get("statut", "en vigueur"), "abroge_par": a_fr.get("abroge_par"),
                    "modifie_par": a_fr.get("modifie_par"),
                    "source": "JO n° 17/1990, édition arabe (saisie manuelle, absent de l'OCR)",
                    "ocr_corrige": None, "contenu_ocr": None, "relu": True, "relu_par": relu_par,
                }
                change = True
    for a in ar.values():
        a.setdefault("relu", False)
        a.setdefault("relu_par", None)
        a.setdefault("contenu_ocr", a["contenu"] if not a["relu"] else None)

    autres = [a for a in arts if not (a.get("texte") == TEXTE and a.get("langue") == "ar"
                                      and str(a["numero"]).isdigit())]
    nouveaux = autres + [ar[n] for n in sorted(ar)]
    ARTICLES.write_text(json.dumps(nouveaux, ensure_ascii=False, indent=2), encoding="utf-8")
    ecrire_rapport(ar)

    relus = sum(a["relu"] for a in ar.values())
    print(f"\narticles.json : {len(nouveaux)} articles, dont {len(ar)} en arabe ({relus} relus).")
    print(f"Rapport : {RAPPORT.relative_to(BASE)}")
    if change and EMB.exists():
        EMB.unlink()
        print("⚠️  Textes arabes modifiés : emb.npy supprimé (vecteurs périmés).\n"
              "   À recalculer : python src/search/semantic.py (Oum Keltoum), puis commit de emb.npy.")


# --------------------------------------------------------------------------- rapport
def ecrire_rapport(ar):
    relus = {n: a for n, a in ar.items() if a.get("relu")}
    avec_ocr = {n: a for n, a in relus.items() if a.get("contenu_ocr")}
    saisis = sorted(n for n, a in relus.items() if not a.get("contenu_ocr"))
    non_relus = sorted(n for n, a in ar.items() if not a.get("relu"))
    manquants = [n for n in range(1, 159) if n not in ar]

    lignes_art, tot_d, tot_n = [], 0, 0
    nb_tot = nb_faux = 0
    par_lot = {lot: [0, 0, 0, 0, 0] for lot in LOTS}   # relus, corrigés, distance, longueur, nombres faux
    for n, a in sorted(avec_ocr.items()):
        ocr, relu = normaliser(a["contenu_ocr"]), normaliser(a["contenu"])
        d = distance(ocr, relu)
        n_relu, n_ocr = nombres(relu), nombres(ocr)
        faux = sum((n_relu - n_ocr).values())
        tot_d, tot_n = tot_d + d, tot_n + len(relu)
        nb_tot, nb_faux = nb_tot + sum(n_relu.values()), nb_faux + faux
        s = par_lot[lot_de(n)]
        s[0] += 1; s[1] += d > 0; s[2] += d; s[3] += len(relu); s[4] += faux
        if d:
            perdus = ", ".join(sorted((n_relu - n_ocr).elements(), key=int)) or "—"
            ajoutes = ", ".join(sorted((n_ocr - n_relu).elements(), key=int)) or "—"
            humain = "oui" if recu(a) != relu else "non (bruit invisible seulement)"
            lignes_art.append(f"| {n} | {lot_de(n)} | {a.get('relu_par')} | {d} | {d / max(len(relu), 1):.1%} "
                              f"| {perdus} | {ajoutes} | {humain} |")

    pct = lambda x, y: f"{x / y:.1%}" if y else "—"
    md = [
        "# Relecture du texte arabe de la loi 90-11",
        "",
        "Généré par `python src/parse/relecture_ar.py fusionner` — ne pas modifier à la main.",
        "",
        "Source : JO n° 17/1990, édition arabe (OCR colonne par colonne, 3 lectures fusionnées, voir docs/ocr.md).",
        "Chaque article a été comparé au PDF et corrigé à la main. Le texte OCR d'origine est gardé dans",
        "`articles.json` (champ `contenu_ocr`) : la différence mesure la qualité de l'OCR arabe.",
        "",
        "## Bilan",
        "",
        "| | Nombre |",
        "|---|---|",
        f"| Articles de la loi (texte d'origine) | 158 |",
        f"| Articles arabes relus | {len(relus)} |",
        f"| dont saisis à la main (absents de l'OCR) | {len(saisis)} : {', '.join(map(str, saisis)) or '—'} |",
        f"| Articles pas encore relus (à ne pas citer) | {len(non_relus)} |",
        f"| Articles encore absents | {len(manquants)} : {', '.join(map(str, manquants)) or '—'} |",
        "",
        "## Qualité de l'OCR arabe (articles relus présents dans l'OCR)",
        "",
        "| Mesure | Valeur |",
        "|---|---|",
        f"| CER (distance d'édition / longueur du texte relu) | {pct(tot_d, tot_n)} ({tot_d} erreurs sur {tot_n} caractères) |",
        f"| Articles avec au moins une correction | {sum(s[1] for s in par_lot.values())} / {len(avec_ocr)} |",
        f"| dont corrigés à la main par les relectrices (hors bruit invisible) | "
        f"{sum(1 for x in avec_ocr.values() if recu(x) != normaliser(x['contenu']))} / {len(avec_ocr)} |",
        f"| Nombres faux ou perdus par l'OCR | {nb_faux} / {nb_tot} ({pct(nb_faux, nb_tot)}) |",
        "",
        "## Par lot",
        "",
        "| Lot | Articles | Relectrice | Relus | Corrigés | CER | Nombres faux |",
        "|---|---|---|---|---|---|---|",
    ]
    for lot, (d0, f0) in LOTS.items():
        s = par_lot[lot]
        qui = next((a.get("relu_par") for n, a in relus.items() if d0 <= n <= f0), None) or "—"
        nb_relus = sum(1 for n in relus if d0 <= n <= f0)
        md.append(f"| {lot} | {d0}-{f0} | {qui} | {nb_relus} / {f0 - d0 + 1} | {s[1]} | {pct(s[2], s[3])} | {s[4]} |")
    md += [
        "",
        "## Articles corrigés",
        "",
        "Nombres « perdus » : présents dans le PDF mais faux ou absents dans l'OCR. "
        "Nombres « en trop » : lus par l'OCR mais absents du PDF.",
        "",
        "| Article | Lot | Relu par | Corrections (caractères) | Taux | Nombres perdus | Nombres en trop | Corrigé à la main |",
        "|---|---|---|---|---|---|---|---|",
        *(lignes_art or ["| — | | | | | | | |"]),
        "",
        "## Articles pas encore relus",
        "",
        ", ".join(map(str, non_relus)) or "Aucun : tout le texte arabe est relu.",
        "",
    ]
    RAPPORT.parent.mkdir(parents=True, exist_ok=True)
    RAPPORT.write_text("\n".join(md), encoding="utf-8")


if __name__ == "__main__":
    commandes = {"decouper": decouper, "verifier": verifier, "fusionner": fusionner}
    if len(sys.argv) != 2 or sys.argv[1] not in commandes:
        sys.exit(__doc__)
    commandes[sys.argv[1]]()

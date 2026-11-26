"""Relecture à la main des textes arabes (remarque de l'enseignant :
« ne pas citer le texte arabe tant qu'il n'est pas relu »).

Textes relus :
    - loi 90-11 (JO n° 17/1990)        → data/processed/articles.json        (lots 1 à 6)
    - ordonnance 96-21 (JO n° 43/1996) → data/processed/ordonnance_96_21_ar.json (lot 7)

Usage (racine du dépôt) :
    python src/parse/relecture_ar.py decouper     # crée les lots à relire (n'écrase jamais un lot existant)
    python src/parse/relecture_ar.py verifier     # vérifie les lots, sans rien modifier
    python src/parse/relecture_ar.py fusionner    # intègre les lots relus + rapport docs/relecture_ar.md

Chaque article arabe reçoit : "relu" (true/false), "relu_par", "contenu_ocr" (texte OCR d'origine,
gardé pour mesurer le CER). Un article arabe avec "relu": false ne doit pas être cité dans une réponse.
"""
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
DOSSIER = BASE / "data/processed/ar/relecture"
RAPPORT = BASE / "docs/relecture_ar.md"
EMB = BASE / "data/processed/emb.npy"
OCR_DIR = BASE / "data/processed/ar"

TEXTES = {
    "Loi 90-11": {
        "fichier": BASE / "data/processed/articles.json", "nb": 158, "version": "1990",
        "jo": "JO n° 17/1990", "ocr": "loi_90_11_ar*.txt",
        "pdf": "data/raw/A1990017.pdf (upgrowth.dz/journal-officiel/archives/1990 → JO n° 17 → PDF عربي)",
    },
    "Ordonnance 96-21": {
        "fichier": BASE / "data/processed/ordonnance_96_21_ar.json", "nb": 22, "version": "1996",
        "jo": "JO n° 43/1996", "ocr": None,   # page déjà dans le fichier
        "pdf": "data/raw/A1996043.pdf (upgrowth.dz/journal-officiel/archives/1996 → JO n° 43 → PDF عربي, pages 7 à 10)",
    },
}
LOTS = {  # lot : (texte, premier article, dernier article, relectrice)
    1: ("Loi 90-11", 1, 26, "Selssabil"), 2: ("Loi 90-11", 27, 53, "Rihab"),
    3: ("Loi 90-11", 54, 79, "Nada"), 4: ("Loi 90-11", 80, 105, "Ikram"),
    5: ("Loi 90-11", 106, 131, "Hadil"), 6: ("Loi 90-11", 132, 158, "Oum Keltoum"),
    7: ("Ordonnance 96-21", 1, 22, "Selssabil"),
}
A_SAISIR = "[À SAISIR]"
ENTETE = re.compile(r"^=== المادة (\d+) ===\s*$")
RELU_PAR = re.compile(r"^#\s*Relu par\s*:\s*(.*)$")
CHIFFRES_AR = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
# bruit de l'OCR qui n'existe jamais dans un texte de loi : marques de direction invisibles,
# traits de colonne « | », symboles isolés
BRUIT = re.compile(r"[‎‏‪-‮|©®\[\]{}<>~^_\\*]")


# --------------------------------------------------------------------------- outils
def charger(texte):
    f = TEXTES[texte]["fichier"]
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []


def arabes(arts, texte):
    return {int(a["numero"]): a for a in arts
            if a.get("texte") == texte and a.get("langue") == "ar" and str(a["numero"]).isdigit()}


def normaliser(t):
    t = unicodedata.normalize("NFC", t or "").translate(CHIFFRES_AR)
    return re.sub(r"\s+", " ", t).strip()


def recu(a):
    """Texte donné à la relectrice : OCR d'origine sans le bruit invisible."""
    return normaliser(BRUIT.sub(" ", a.get("contenu_ocr") or a["contenu"]))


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


def lot_de(texte, n):
    return next(i for i, (t, d, f, _) in LOTS.items() if t == texte and d <= n <= f)


def pages_ocr(texte):
    """Page PDF de chaque article (aide pour les relectrices)."""
    pages = {n: a.get("page") for n, a in arabes(charger(texte), texte).items() if a.get("page")}
    motif = TEXTES[texte]["ocr"]
    if not motif:
        return pages
    entete = re.compile(r"(?m)^[^\nء-ي]{0,6}(?:[ء-ي]\s+)?"
                        r"ا?ل?م[اـلأح]{0,2}ل?ا?دة\s+(\d+|الأولى)\s*[:؛.]")
    for f in sorted(OCR_DIR.glob(motif)):
        contenu = f.read_text(encoding="utf-8")
        reperes = [(m.start(), int(m.group(1))) for m in re.finditer(r"===== Page (\d+) =====", contenu)]
        for m in entete.finditer(contenu):
            n = 1 if m.group(1) == "الأولى" else int(m.group(1))
            pages.setdefault(n, max((p for pos, p in reperes if pos <= m.start()), default=None))
    return pages


# --------------------------------------------------------------------------- découper
def decouper():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    for lot, (texte, debut, fin, qui) in LOTS.items():
        chemin = DOSSIER / f"lot_{lot}.txt"
        if chemin.exists():
            print(f"lot_{lot}.txt existe déjà : non écrasé (supprimez-le pour le recréer)")
            continue
        conf = TEXTES[texte]
        if not conf["fichier"].exists():
            print(f"lot_{lot}.txt : {conf['fichier'].name} absent, lot non créé")
            continue
        ar, pages = arabes(charger(texte), texte), pages_ocr(texte)
        manquants = [n for n in range(debut, fin + 1) if n not in ar]
        lignes = [
            f"# Relecture : {texte}, édition arabe ({conf['jo']}) — lot {lot} : articles {debut} à {fin}",
            f"# Relectrice prévue : {qui}",
            f"# PDF : {conf['pdf']}",
            "#",
            "# Règles :",
            "# 1. Corriger le texte sous chaque en-tête pour qu'il soit IDENTIQUE au PDF (lettres, chiffres, ponctuation).",
            "# 2. Vérifier en priorité les CHIFFRES, surtout les nombres entre parenthèses : « ثلاث (3) سنوات ».",
            "# 3. Ne pas modifier, ajouter ou supprimer les lignes « === المادة N === ».",
            f"# 4. {A_SAISIR} = article absent de l'OCR : remplacer cette ligne par le texte recopié du PDF.",
            "# 5. Ne pas traduire et ne pas compléter avec le texte français (version différente).",
            "# 6. Les lignes qui commencent par # sont des commentaires : elles sont ignorées.",
            "# 7. Lot terminé : écrire votre prénom après « Relu par : » ci-dessous, puis commit de ce seul fichier.",
        ]
        if texte == "Ordonnance 96-21":
            lignes.append("# 8. Garder dans chaque article le texte de la loi 90-11 qu'il recopie (entre guillemets).")
        lignes += ["#", f"# Articles à saisir dans ce lot : {', '.join(map(str, manquants)) or 'aucun'}",
                   "#", "# Relu par :", ""]
        for n in range(debut, fin + 1):
            lignes.append(f"=== المادة {n} ===")
            p = pages.get(n)
            if p is None and n not in ar:
                voisins = sorted({pages[k] for k in (n - 1, n + 1) if pages.get(k)})
                p = "/".join(map(str, voisins)) or None
            if p:
                lignes.append(f"# page PDF : {p}")
            lignes.append(normaliser(BRUIT.sub(" ", ar[n]["contenu"])) if n in ar else A_SAISIR)
            lignes.append("")
        chemin.write_text("\n".join(lignes), encoding="utf-8")
        print(f"lot_{lot}.txt : {texte}, articles {debut}-{fin} ({fin - debut + 1} articles, "
              f"{len(manquants)} à saisir) → {qui}")


# --------------------------------------------------------------------------- lire / vérifier
def lire_lot(lot):
    """Retourne (relu_par, {numero: texte}, erreurs, avertissements)."""
    chemin = DOSSIER / f"lot_{lot}.txt"
    if not chemin.exists():
        return "", {}, [f"fichier {chemin.name} absent"], []
    _, debut, fin, _ = LOTS[lot]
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
                avert.append(f"article {n} : lettres latines « {' '.join(re.findall(r'[A-Za-zÀ-ÿ]+', t)[:3])} »")
            if BRUIT.search(t):
                avert.append(f"article {n} : caractères parasites de l'OCR « {' '.join(sorted(set(BRUIT.findall(t))))} »")
    return relu_par, textes, erreurs, avert


def verifier(afficher=True):
    bilan, cache = {}, {}
    for lot, (texte, _, _, qui) in LOTS.items():
        if texte not in cache:
            cache[texte] = arabes(charger(texte), texte)
        ar = cache[texte]
        relu_par, textes, erreurs, avert = lire_lot(lot)
        inchanges = [n for n, t in textes.items() if n in ar and recu(ar[n]) == t]
        bilan[lot] = (relu_par, textes, erreurs, avert)
        if afficher:
            etat = "ERREURS" if erreurs else ("relu" if relu_par else "pas encore relu (« Relu par » vide)")
            print(f"\n== lot {lot} — {texte} ({qui}) : {etat}" + (f" — par {relu_par}" if relu_par else ""))
            for e in erreurs:
                print("   ❌", e)
            for a in avert:
                print("   ⚠️ ", a)
            if relu_par and not erreurs:
                print(f"   {len(textes)} articles, {len(textes) - len(inchanges)} modifiés, {len(inchanges)} inchangés")
    return bilan


# --------------------------------------------------------------------------- fusionner
def fusionner():
    bilan = verifier(afficher=True)
    tous_ar, emb_perime = {}, False
    for texte, conf in TEXTES.items():
        if not conf["fichier"].exists():
            continue
        arts = charger(texte)
        ar = arabes(arts, texte)
        fr = {a["numero"]: a for a in arts if a.get("texte") == texte and a.get("langue") == "fr"}
        change = False
        for lot, (relu_par, textes, erreurs, _) in bilan.items():
            if LOTS[lot][0] != texte or erreurs or not relu_par:
                continue
            for n, t in textes.items():
                if n in ar:
                    a = ar[n]
                    if not a.get("contenu_ocr"):
                        a["contenu_ocr"] = a["contenu"]
                    if a["contenu"] != t or not a.get("relu") or a.get("relu_par") != relu_par:
                        change = change or a["contenu"] != t
                        a["contenu"], a["relu"], a["relu_par"] = t, True, relu_par
                else:
                    a_fr, prec = fr.get(str(n), {}), ar.get(n - 1, {})
                    ar[n] = {
                        "texte": texte, "numero": str(n), "chapitre": prec.get("chapitre"),
                        "contenu": t, "version": conf["version"], "langue": "ar",
                        "statut": a_fr.get("statut", "en vigueur"), "abroge_par": a_fr.get("abroge_par"),
                        "modifie_par": a_fr.get("modifie_par"),
                        "source": f"{conf['jo']}, édition arabe (saisie manuelle, absent de l'OCR)",
                        "contenu_ocr": None, "relu": True, "relu_par": relu_par,
                    }
                    change = True
        for a in ar.values():
            a.setdefault("relu", False)
            a.setdefault("relu_par", None)
            if not a["relu"] and not a.get("contenu_ocr"):
                a["contenu_ocr"] = a["contenu"]
        autres = [a for a in arts if not (a.get("texte") == texte and a.get("langue") == "ar"
                                          and str(a["numero"]).isdigit())]
        conf["fichier"].write_text(json.dumps(autres + [ar[n] for n in sorted(ar)],
                                              ensure_ascii=False, indent=2), encoding="utf-8")
        tous_ar[texte] = ar
        print(f"\n{conf['fichier'].relative_to(BASE)} : {texte}, {sum(a['relu'] for a in ar.values())} / "
              f"{conf['nb']} articles arabes relus")
        if change and conf["fichier"].name == "articles.json":
            emb_perime = True

    ecrire_rapport(tous_ar)
    print(f"Rapport : {RAPPORT.relative_to(BASE)}")
    if emb_perime and EMB.exists():
        EMB.unlink()
        print("⚠️  Textes arabes de articles.json modifiés : emb.npy supprimé (vecteurs périmés).\n"
              "   À recalculer : python src/search/semantic.py (Oum Keltoum), puis commit de emb.npy.")


# --------------------------------------------------------------------------- rapport
def ecrire_rapport(tous_ar):
    pct = lambda x, y: f"{x / y:.1%}" if y else "—"
    md = ["# Relecture des textes arabes", "",
          "Généré par `python src/parse/relecture_ar.py fusionner` — ne pas modifier à la main.", "",
          "Chaque article arabe est comparé au PDF du Journal officiel et corrigé à la main. Le texte OCR d'origine",
          "est gardé (champ `contenu_ocr`) : la différence entre les deux mesure la qualité de l'OCR arabe",
          "(OCR colonne par colonne, plusieurs lectures fusionnées : voir docs/ocr.md).", ""]
    lignes_lots, lignes_art = [], []
    for texte, ar in tous_ar.items():
        conf = TEXTES[texte]
        relus = {n: a for n, a in ar.items() if a.get("relu")}
        avec_ocr = {n: a for n, a in relus.items() if a.get("contenu_ocr")}
        saisis = sorted(n for n, a in relus.items() if not a.get("contenu_ocr"))
        manquants = [n for n in range(1, conf["nb"] + 1) if n not in ar]
        d_tot = n_tot = nb_tot = nb_faux = humains = 0
        par_lot = {lot: [0, 0, 0, 0] for lot, v in LOTS.items() if v[0] == texte}  # corrigés, dist, long, nombres faux
        for n, a in sorted(avec_ocr.items()):
            ocr, relu = normaliser(a["contenu_ocr"]), normaliser(a["contenu"])
            d = distance(ocr, relu)
            n_relu, n_ocr = nombres(relu), nombres(ocr)
            faux = sum((n_relu - n_ocr).values())
            humain = recu(a) != relu
            d_tot, n_tot, nb_tot, nb_faux = d_tot + d, n_tot + len(relu), nb_tot + sum(n_relu.values()), nb_faux + faux
            humains += humain
            s = par_lot[lot_de(texte, n)]
            s[0] += d > 0; s[1] += d; s[2] += len(relu); s[3] += faux
            if d:
                perdus = ", ".join(sorted((n_relu - n_ocr).elements(), key=int)) or "—"
                en_trop = ", ".join(sorted((n_ocr - n_relu).elements(), key=int)) or "—"
                lignes_art.append(f"| {texte} | {n} | {a.get('relu_par')} | {d} | {d / max(len(relu), 1):.1%} "
                                  f"| {perdus} | {en_trop} | {'oui' if humain else 'non (bruit invisible seulement)'} |")
        md += [f"## {texte} ({conf['jo']})", "",
               "| | Nombre |", "|---|---|",
               f"| Articles du texte d'origine | {conf['nb']} |",
               f"| Articles relus | {len(relus)} |",
               f"| dont saisis à la main (absents de l'OCR) | {len(saisis)} : {', '.join(map(str, saisis)) or '—'} |",
               f"| Articles pas encore relus (à ne pas citer) | {len(ar) - len(relus)} |",
               f"| Articles encore absents | {len(manquants)} : {', '.join(map(str, manquants)) or '—'} |",
               f"| CER de l'OCR (sur les articles relus) | {pct(d_tot, n_tot)} ({d_tot} erreurs sur {n_tot} caractères) |",
               f"| Articles corrigés à la main (hors bruit invisible) | {humains} / {len(avec_ocr)} |",
               f"| Nombres faux ou perdus par l'OCR | {nb_faux} / {nb_tot} ({pct(nb_faux, nb_tot)}) |", ""]
        for lot, s in par_lot.items():
            _, d0, f0, qui = LOTS[lot]
            nb_relus = sum(1 for n in relus if d0 <= n <= f0)
            relu_par = next((a.get("relu_par") for n, a in relus.items() if d0 <= n <= f0), None) or "—"
            lignes_lots.append(f"| {lot} | {texte} | {d0}-{f0} | {qui} | {relu_par} | {nb_relus} / {f0 - d0 + 1} "
                               f"| {s[0]} | {pct(s[1], s[2])} | {s[3]} |")
    md += ["## Par lot", "",
           "| Lot | Texte | Articles | Prévue | Relu par | Relus | Corrigés | CER | Nombres faux |",
           "|---|---|---|---|---|---|---|---|---|", *lignes_lots, "",
           "## Articles corrigés", "",
           "Nombres « perdus » : présents dans le PDF mais faux ou absents dans l'OCR. "
           "Nombres « en trop » : lus par l'OCR mais absents du PDF.", "",
           "| Texte | Article | Relu par | Corrections (caractères) | Taux | Nombres perdus | Nombres en trop | Corrigé à la main |",
           "|---|---|---|---|---|---|---|---|", *(lignes_art or ["| — | | | | | | | |"]), "",
           "## Articles pas encore relus", ""]
    for texte, ar in tous_ar.items():
        reste = sorted(n for n, a in ar.items() if not a.get("relu"))
        md.append(f"- {texte} : {', '.join(map(str, reste)) or 'aucun, tout le texte est relu'}")
    RAPPORT.parent.mkdir(parents=True, exist_ok=True)
    RAPPORT.write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    commandes = {"decouper": decouper, "verifier": verifier, "fusionner": fusionner}
    if len(sys.argv) != 2 or sys.argv[1] not in commandes:
        sys.exit(__doc__)
    commandes[sys.argv[1]]()

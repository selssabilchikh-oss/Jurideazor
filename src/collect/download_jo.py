"""Télécharge les derniers numéros du Journal officiel (édition française) depuis JORADP.

Usage :
    python src/collect/download_jo.py              # les 2 derniers numéros
    python src/collect/download_jo.py --nombre 5   # les 5 derniers
    python src/collect/download_jo.py --annee 2026 --numeros 76 77

- Les PDF sont enregistrés dans data/raw/pdf/ (ignoré par Git).
- Les métadonnées (lien source, date, taille, empreinte SHA-256) vont dans
  data/processed/jo_metadata.json.
- Un PDF déjà présent n'est pas re-téléchargé : la collecte peut être relancée
  sans créer de doublons.
"""

import argparse
import hashlib
import json
import re
import time
from datetime import datetime
from pathlib import Path

import requests

BASE_URL = "https://www.joradp.dz"
ACCUEIL_URL = BASE_URL + "/HFR/Accueil.htm"
PDF_URL = BASE_URL + "/FTP/jo-francais/{annee}/F{annee}{numero:03d}.pdf"

USER_AGENT = "Jurideazor/0.1 (projet etudiant M1 IA, Universite Constantine 2)"
PAUSE_SECONDES = 3  # pause entre deux requêtes pour ne pas surcharger le site

RACINE = Path(__file__).resolve().parents[2]
DOSSIER_PDF = RACINE / "data" / "raw" / "pdf"
FICHIER_META = RACINE / "data" / "processed" / "jo_metadata.json"

MOIS = {
    "janvier": 1, "fevrier": 2, "février": 2, "mars": 3, "avril": 4, "mai": 5,
    "juin": 6, "juillet": 7, "aout": 8, "août": 8, "septembre": 9,
    "octobre": 10, "novembre": 11, "decembre": 12, "décembre": 12,
}


def session_http():
    s = requests.Session()
    s.headers["User-Agent"] = USER_AGENT
    return s


def derniers_numeros(s, nombre):
    """Lit la page d'accueil et renvoie les derniers numéros publiés.

    Exemple de ligne lue : "Journal officiel n° 77 du 04 Novembre 2026".
    """
    r = s.get(ACCUEIL_URL, timeout=30)
    r.raise_for_status()
    r.encoding = r.apparent_encoding
    motif = re.compile(
        r"Journal officiel n\S*\s*(\d+)\s+du\s+(\d{1,2})\s+([A-Za-zéèûôÉ]+)\s+(\d{4})",
        re.IGNORECASE,
    )
    trouves = []
    for numero, jour, mois, annee in motif.findall(r.text):
        mois_num = MOIS.get(mois.lower())
        date = f"{annee}-{mois_num:02d}-{int(jour):02d}" if mois_num else None
        item = {"annee": int(annee), "numero": int(numero), "date_publication": date}
        if item not in trouves:
            trouves.append(item)
    return trouves[:nombre]


def charger_meta():
    if FICHIER_META.exists():
        return json.loads(FICHIER_META.read_text(encoding="utf-8"))
    return []


def sauver_meta(meta):
    FICHIER_META.parent.mkdir(parents=True, exist_ok=True)
    meta.sort(key=lambda m: (m["annee"], m["numero"]))
    FICHIER_META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


def telecharger_fichier(s, url, chemin, essais=3):
    """Télécharge par morceaux dans un fichier temporaire, puis le renomme.

    Le serveur JORADP est parfois lent : on lit en flux (stream) et on
    réessaie en cas d'échec. Un téléchargement interrompu ne laisse jamais
    de PDF incomplet.
    """
    tmp = chemin.with_suffix(".part")
    for essai in range(1, essais + 1):
        try:
            with s.get(url, timeout=(15, 60), stream=True) as r:
                r.raise_for_status()
                if "pdf" not in r.headers.get("Content-Type", ""):
                    raise ValueError(f"{url} n'a pas renvoye un PDF")
                attendu = int(r.headers.get("Content-Length", 0))
                with open(tmp, "wb") as f:
                    for morceau in r.iter_content(64 * 1024):
                        f.write(morceau)
            if attendu and tmp.stat().st_size != attendu:
                raise IOError(f"taille recue {tmp.stat().st_size} != {attendu}")
            tmp.replace(chemin)
            return
        except (requests.RequestException, IOError) as e:
            print(f"  essai {essai}/{essais} echoue : {e}")
            tmp.unlink(missing_ok=True)
            if essai == essais:
                raise
            time.sleep(PAUSE_SECONDES * essai)


def telecharger(s, annee, numero, date_publication=None):
    """Télécharge un numéro. Renvoie sa fiche de métadonnées."""
    url = PDF_URL.format(annee=annee, numero=numero)
    nom = f"F{annee}{numero:03d}.pdf"
    chemin = DOSSIER_PDF / nom

    if chemin.exists():
        print(f"[deja present] {nom}")
        contenu = chemin.read_bytes()
        nouveau = False
    else:
        print(f"[telechargement] {url}")
        DOSSIER_PDF.mkdir(parents=True, exist_ok=True)
        telecharger_fichier(s, url, chemin)
        contenu = chemin.read_bytes()
        nouveau = True

    fiche = {
        "id": f"JO-{annee}-{numero:03d}",
        "annee": annee,
        "numero": numero,
        "date_publication": date_publication,
        "langue": "fr",
        "source": "JORADP",
        "url_source": url,
        "fichier": str(chemin.relative_to(RACINE)).replace("\\", "/"),
        "taille_octets": len(contenu),
        "sha256": hashlib.sha256(contenu).hexdigest(),
        "date_collecte": datetime.now().isoformat(timespec="seconds"),
    }
    return fiche, nouveau


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--nombre", type=int, default=2, help="nombre de derniers numéros (défaut : 2)")
    p.add_argument("--annee", type=int, help="année (avec --numeros)")
    p.add_argument("--numeros", type=int, nargs="+", help="numéros précis à télécharger")
    args = p.parse_args()

    s = session_http()
    if args.numeros:
        if not args.annee:
            p.error("--numeros demande aussi --annee")
        cibles = [{"annee": args.annee, "numero": n, "date_publication": None} for n in args.numeros]
    else:
        cibles = derniers_numeros(s, args.nombre)
        time.sleep(PAUSE_SECONDES)
    if not cibles:
        raise SystemExit("Aucun numero trouve sur la page d'accueil.")

    meta = charger_meta()
    par_id = {m["id"]: m for m in meta}

    for c in cibles:
        fiche, nouveau = telecharger(s, c["annee"], c["numero"], c["date_publication"])
        ancienne = par_id.get(fiche["id"])
        if ancienne and ancienne["sha256"] == fiche["sha256"]:
            continue  # rien de nouveau : on garde la fiche d'origine
        if ancienne and not fiche["date_publication"]:
            fiche["date_publication"] = ancienne.get("date_publication")
        par_id[fiche["id"]] = fiche
        if nouveau:
            time.sleep(PAUSE_SECONDES)

    sauver_meta(list(par_id.values()))
    print(f"{len(par_id)} numero(s) dans {FICHIER_META.relative_to(RACINE)}")


if __name__ == "__main__":
    main()

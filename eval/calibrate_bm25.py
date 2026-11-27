"""Calibre le seuil BM25 sur calibration.json puis l'évalue sur questions.json.

Les questions de test ne servent jamais à choisir les seuils.
Pour une langue sans exemples hors périmètre dans le jeu de calibration,
le seuil existant est conservé et signalé comme provisoire.
"""

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.search.bm25 import SEUIL, search


CALIBRATION_PATH = ROOT / "eval" / "calibration.json"
QUESTIONS_PATH = ROOT / "eval" / "questions.json"
OUTPUT_PATH = ROOT / "eval" / "bm25_seuil_evaluation.json"


def score_max(question: str) -> float:
    """Retourne le score du premier résultat, sans appliquer le seuil."""
    resultats = search(question, k=1, seuil=False)
    return float(resultats[0][2]) if resultats else 0.0


def choisir_seuil(exemples: list, langue: str, seuil_existant: float):
    """Choisit le seuil maximisant la balanced accuracy sur la calibration."""
    groupes = [
        (score_max(exemple["question"]), exemple.get("niveau") != "hors")
        for exemple in exemples
        if exemple.get("langue") == langue
    ]
    positifs = [score for score, positif in groupes if positif]
    negatifs = [score for score, positif in groupes if not positif]

    if not positifs or not negatifs:
        return seuil_existant, {
            "statut": "non_calibrable",
            "raison": "Il faut des exemples positifs et hors périmètre dans cette langue.",
            "positifs": len(positifs),
            "negatifs": len(negatifs),
        }

    seuils = sorted(set(score for score, _ in groupes))
    evaluations = []
    for seuil in seuils:
        tp = sum(1 for score in positifs if score >= seuil)
        fn = len(positifs) - tp
        tn = sum(1 for score in negatifs if score < seuil)
        fp = len(negatifs) - tn
        sensibilite = tp / len(positifs)
        specificite = tn / len(negatifs)
        evaluations.append((
            (sensibilite + specificite) / 2,
            seuil,
            tp, fp, tn, fn,
        ))

    # En cas d'égalité, retenir le seuil le plus élevé (plus strict).
    meilleur = max(evaluations, key=lambda item: (item[0], item[1]))
    seuil_brut = meilleur[1]
    # Arrondi vers le bas à 2 décimales pour ne pas rejeter un positif
    # dont le score est égal au seuil brut à cause de l'arrondi.
    seuil = math.floor(seuil_brut * 100) / 100
    return seuil, {
        "statut": "calibre",
        "positifs": len(positifs),
        "negatifs": len(negatifs),
        "seuil_brut": round(seuil_brut, 6),
        "balanced_accuracy": round(meilleur[0], 4),
        "TP": meilleur[2],
        "FP": meilleur[3],
        "TN": meilleur[4],
        "FN": meilleur[5],
    }


def main():
    calibration = json.loads(CALIBRATION_PATH.read_text(encoding="utf-8"))
    questions = json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))

    seuils = {}
    details_calibration = {}
    for langue in ("fr", "ar"):
        seuils[langue], details_calibration[langue] = choisir_seuil(
            calibration, langue, SEUIL[langue]
        )

    tp = fp = tn = fn = 0
    details_questions = []
    for question in questions:
        score = score_max(question["question"])
        accepte = score >= seuils[question["langue"]]
        dans_perimetre = question.get("niveau") != "hors"

        if dans_perimetre and accepte:
            tp += 1
        elif dans_perimetre and not accepte:
            fn += 1
        elif not dans_perimetre and accepte:
            fp += 1
        else:
            tn += 1

        details_questions.append({
            "id": question["id"],
            "langue": question["langue"],
            "score_top1": round(score, 4),
            "seuil": seuils[question["langue"]],
            "attendu": "dans_perimetre" if dans_perimetre else "hors_perimetre",
            "decision": "accepter" if accepte else "refuser",
            "correct": accepte == dans_perimetre,
        })

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    taux_refus_hors = tn / (tn + fp) if tn + fp else 0.0
    taux_faux_refus = fn / (tp + fn) if tp + fn else 0.0

    resultat = {
        "methode": "Seuil BM25 calibre uniquement sur calibration.json",
        "seuils_retenus": seuils,
        "calibration": details_calibration,
        "evaluation_questions": {
            "nombre_questions": len(questions),
            "matrice_confusion": {"TP": tp, "FP": fp, "TN": tn, "FN": fn},
            "precision_acceptation": round(precision, 4),
            "recall_acceptation": round(recall, 4),
            "taux_refus_hors_perimetre": round(taux_refus_hors, 4),
            "taux_faux_refus": round(taux_faux_refus, 4),
            "details": details_questions,
        },
    }

    OUTPUT_PATH.write_text(
        json.dumps(resultat, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("CALIBRATION BM25")
    print(f"Seuils retenus : {seuils}")
    for langue, info in details_calibration.items():
        print(f"{langue}: {info}")
    print("\nÉVALUATION SUR questions.json")
    print(f"TP={tp} | FP={fp} | TN={tn} | FN={fn}")
    print(f"Taux de refus hors périmètre : {taux_refus_hors:.2%}")
    print(f"Taux de faux refus : {taux_faux_refus:.2%}")
    print(f"Détails : {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

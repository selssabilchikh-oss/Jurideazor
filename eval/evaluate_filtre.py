"""Évalue le filtre travail/non-travail sur les 20 exemples annotés."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.filter.filtre_travail import est_droit_du_travail


SAMPLE_PATH = ROOT / "eval" / "filtre_echantillon.json"
OUTPUT_PATH = ROOT / "eval" / "filtre_evaluation.json"


def main():
    exemples = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))

    tp = fp = tn = fn = 0
    details = []

    for exemple in exemples:
        attendu = exemple["droit_du_travail"] == "oui"
        predit = est_droit_du_travail(exemple.get("titre", ""))

        if attendu and predit:
            tp += 1
        elif not attendu and predit:
            fp += 1
        elif not attendu and not predit:
            tn += 1
        else:
            fn += 1

        details.append({
            "id": exemple.get("id"),
            "titre": exemple.get("titre"),
            "attendu": "oui" if attendu else "non",
            "prediction": "oui" if predit else "non",
            "correct": attendu == predit,
        })

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    accuracy = (tp + tn) / len(exemples) if exemples else 0.0

    evaluation = {
        "methode": "Filtre lexical sur le titre",
        "nombre_exemples": len(exemples),
        "matrice_confusion": {"TP": tp, "FP": fp, "TN": tn, "FN": fn},
        "metriques": {
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
            "accuracy": round(accuracy, 4),
        },
        "details": details,
    }

    OUTPUT_PATH.write_text(
        json.dumps(evaluation, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("ÉVALUATION DU FILTRE TRAVAIL / NON-TRAVAIL")
    print(f"Exemples : {len(exemples)}")
    print(f"TP={tp} | FP={fp} | TN={tn} | FN={fn}")
    print(f"Precision : {precision:.2%}")
    print(f"Recall    : {recall:.2%}")
    print(f"F1-score  : {f1:.2%}")
    print(f"Accuracy  : {accuracy:.2%}")
    print(f"Détails : {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

"""Évalue le filtre travail/non-travail sur un jeu de titres annotés."""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.filter.filtre_travail import est_droit_du_travail


def main():
    parser = argparse.ArgumentParser(
        description="Évaluer le filtre sur un fichier JSON de titres annotés."
    )
    parser.add_argument(
        "fichier",
        nargs="?",
        default="eval/filtre_echantillon.json",
        help="Fichier JSON à évaluer (défaut : eval/filtre_echantillon.json).",
    )
    args = parser.parse_args()

    input_path = Path(args.fichier)
    if not input_path.is_absolute():
        input_path = ROOT / input_path
    if not input_path.exists():
        parser.error(f"Fichier introuvable : {input_path}")

    exemples = json.loads(input_path.read_text(encoding="utf-8"))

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

    total = len(exemples)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    accuracy = (tp + tn) / total if total else 0.0

    evaluation = {
        "methode": "Filtre lexical sur le titre",
        "fichier_evalue": str(input_path.relative_to(ROOT)) if input_path.is_relative_to(ROOT) else str(input_path),
        "nombre_exemples": total,
        "matrice_confusion": {"TP": tp, "FP": fp, "TN": tn, "FN": fn},
        "metriques": {
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
            "accuracy": round(accuracy, 4),
        },
        "details": details,
    }

    if input_path.stem == "filtre_echantillon":
        output_path = ROOT / "eval" / "filtre_evaluation.json"
    else:
        output_path = input_path.with_name(f"{input_path.stem}_evaluation.json")

    output_path.write_text(
        json.dumps(evaluation, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("ÉVALUATION DU FILTRE TRAVAIL / NON-TRAVAIL")
    print(f"Fichier : {input_path}")
    print(f"Exemples : {total}")
    print(f"TP={tp} | FP={fp} | TN={tn} | FN={fn}")
    print(f"Precision : {precision:.2%}")
    print(f"Recall    : {recall:.2%}")
    print(f"F1-score  : {f1:.2%}")
    print(f"Accuracy  : {accuracy:.2%}")
    print(f"Détails : {output_path}")


if __name__ == "__main__":
    main()

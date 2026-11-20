
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

RESULTS_PATH = ROOT / "eval" / "bm25_results.json"
OUTPUT_PATH = ROOT / "eval" / "bm25_evaluation.json"


GROUND_TRUTH = {
    "Q01": ["33"],
    "Q02": ["33"],
    "Q03": ["8", "9", "10", "11"],
    "Q04": ["5", "7"],
    "Q05": ["12", "12 bis"],
    "Q06": ["6", "7"],
    "Q07": ["12"],
    "Q08": ["12"],
    "Q09": ["73-2", "73-3", "73-4"],
    "Q11": ["39", "40", "41"],
    "Q12": ["68", "120"],
    "Q13": ["22"],
    "Q14": ["31"],
    "Q15": ["32"],
    "Q16": ["39"],
    "Q17": ["84"],
}

def normalize_article(number):
    return str(number).strip().lower().replace(" ", "")


def evaluate_bm25():
    with open(RESULTS_PATH, "r", encoding="utf-8") as f:
        results = json.load(f)

    evaluation = {}
    total_recall = 0
    total_precision = 0
    total_mrr = 0
    total_hits = 0
    total_relevant = 0
    total_retrieved_relevant = 0

    for question_id, expected in GROUND_TRUTH.items():

        retrieved = results[question_id]["results"][:5]

        expected_normalized = {
            normalize_article(a) for a in expected
        }

        retrieved_articles = [
            normalize_article(r["numero"])
            for r in retrieved
        ]

        relevant_positions = [
            i + 1
            for i, article in enumerate(retrieved_articles)
            if article in expected_normalized
        ]

        relevant_found = len(set(retrieved_articles) & expected_normalized)

        recall = relevant_found / len(expected_normalized)

        precision = relevant_found / 5

        reciprocal_rank = (
            1 / min(relevant_positions)
            if relevant_positions else 0
        )

        hit = 1 if relevant_found > 0 else 0

        evaluation[question_id] = {
            "expected_articles": expected,
            "retrieved_articles": retrieved_articles,
            "relevant_found": relevant_found,
            "Recall@5": round(recall, 4),
            "Precision@5": round(precision, 4),
            "MRR": round(reciprocal_rank, 4),
            "Hit@5": hit
        }

        total_recall += recall
        total_precision += precision
        total_mrr += reciprocal_rank
        total_hits += hit
        total_relevant += len(expected_normalized)
        total_retrieved_relevant += relevant_found

    n = len(GROUND_TRUTH)

    metrics = {
        "number_of_questions": n,
        "Hit@5": round(total_hits / n, 4),
        "Recall@5": round(total_recall / n, 4),
        "Micro_Recall@5": round(
            total_retrieved_relevant / total_relevant, 4
        ),
        "Precision@5": round(total_precision / n, 4),
        "MRR": round(total_mrr / n, 4)
    }

    output = {
        "metrics": metrics,
        "per_question": evaluation,
        "excluded_questions": ["Q10", "Q18", "Q19", "Q20"]
    }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=4)

    print("\n========== BM25 EVALUATION ==========")

    for metric, value in metrics.items():
        if isinstance(value, float):
            print(f"{metric}: {value * 100:.2f}%")
        else:
            print(f"{metric}: {value}")

    print("\n========== PER QUESTION ==========")

    for q, values in evaluation.items():
        print(
            f"{q}: Recall@5={values['Recall@5']:.2f}, "
            f"Precision@5={values['Precision@5']:.2f}, "
            f"MRR={values['MRR']:.2f}"
        )

    print("\nEvaluation saved successfully!")
    print(OUTPUT_PATH)


if __name__ == "__main__":
    evaluate_bm25()

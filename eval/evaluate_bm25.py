
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

RESULTS_PATH = ROOT / "bm25_results.json"
OUTPUT_PATH = ROOT / "bm25_evaluation.json"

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
    "Q17": ["84"]
}

K = 5


def normalize_article(numero):
    """Normaliser le numero de l'article."""
    return re.sub(r"\s+", "", str(numero).lower().strip())


def main():

    with open(RESULTS_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    total_questions = 0
    total_hits = 0
    total_rr = 0
    total_precision = 0
    total_recall = 0

    details = {}

    print("=" * 65)
    print("          EVALUATION BM25 - JURIDEAZOR")
    print("=" * 65)

    for question_id, relevant_articles in GROUND_TRUTH.items():

        question_data = data.get(question_id)

        if question_data is None:
            print(f"\n{question_id}: QUESTION INTROUVABLE")
            continue

        if question_data.get("hors_perimetre", False):
            continue

        results = question_data.get("results", [])[:K]

        retrieved_articles = [
            normalize_article(result["numero"])
            for result in results
            if "numero" in result
        ]

        # Eviter les doublons
        retrieved_articles = list(dict.fromkeys(retrieved_articles))

        relevant = {
            normalize_article(article)
            for article in relevant_articles
        }

        relevant_retrieved = [
            article for article in retrieved_articles
            if article in relevant
        ]

        hit = 1 if relevant_retrieved else 0

        reciprocal_rank = 0

        for rank, article in enumerate(retrieved_articles, start=1):
            if article in relevant:
                reciprocal_rank = 1 / rank
                break

        precision = len(relevant_retrieved) / K
        recall = len(set(relevant_retrieved)) / len(relevant)

        total_questions += 1
        total_hits += hit
        total_rr += reciprocal_rank
        total_precision += precision
        total_recall += recall

        details[question_id] = {
            "articles_attendus": relevant_articles,
            "articles_retrouves": retrieved_articles,
            "hit_at_5": hit,
            "reciprocal_rank": round(reciprocal_rank, 4),
            "precision_at_5": round(precision, 4),
            "recall_at_5": round(recall, 4)
        }

        print(f"\n{question_id}")
        print(f"Articles attendus : {relevant_articles}")
        print(f"Articles retrouves : {retrieved_articles}")
        print(f"Hit@5 : {hit}")
        print(f"MRR : {reciprocal_rank:.4f}")
        print(f"Precision@5 : {precision:.4f}")
        print(f"Recall@5 : {recall:.4f}")

    if total_questions == 0:
        print("\nAucune question n'a ete evaluee.")
        return

    global_metrics = {
        "nombre_questions": total_questions,
        "hit_at_5": round(total_hits / total_questions, 4),
        "mrr": round(total_rr / total_questions, 4),
        "precision_at_5": round(total_precision / total_questions, 4),
        "recall_at_5": round(total_recall / total_questions, 4)
    }

    evaluation = {
        "method": "BM25",
        "k": K,
        "global_metrics": global_metrics,
        "details": details
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(evaluation, file, ensure_ascii=False, indent=4)

    print("\n")
    print("=" * 65)
    print("              RESULTATS GLOBAUX")
    print("=" * 65)

    print(f"Questions evaluees : {total_questions}")
    print(f"Hit@5 : {global_metrics['hit_at_5'] * 100:.2f}%")
    print(f"MRR : {global_metrics['mrr'] * 100:.2f}%")
    print(f"Precision@5 : {global_metrics['precision_at_5'] * 100:.2f}%")
    print(f"Recall@5 : {global_metrics['recall_at_5'] * 100:.2f}%")

    print("=" * 65)
    print(f"\nFichier genere : {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

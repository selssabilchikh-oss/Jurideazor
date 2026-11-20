
import json
from pathlib import Path



ROOT = Path(__file__).resolve().parent
RESULTS_PATH = ROOT / "bm25_results.json"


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
    """Normaliser le numéro d'article pour faciliter la comparaison."""
    return " ".join(str(numero).lower().strip().split())


def main():

    with open(RESULTS_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    total_questions = 0
    total_hits = 0
    total_reciprocal_rank = 0
    total_precision = 0
    total_recall = 0

    print("=" * 65)
    print("             EVALUATION BM25 - JURIDEAZOR")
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
        total_reciprocal_rank += reciprocal_rank
        total_precision += precision
        total_recall += recall

        print(f"\n{question_id}")
        print(f"Articles attendus : {relevant_articles}")
        print(f"Articles retrouvés : {retrieved_articles}")
        print(f"Hit@{K} : {hit}")
        print(f"Reciprocal Rank : {reciprocal_rank:.4f}")
        print(f"Precision@{K} : {precision:.4f}")
        print(f"Recall@{K} : {recall:.4f}")

   
    if total_questions == 0:
        print("\nAucune question n'a été évaluée.")
        return

    hit_at_k = total_hits / total_questions
    mrr = total_reciprocal_rank / total_questions
    precision_at_k = total_precision / total_questions
    recall_at_k = total_recall / total_questions

    print("\n")
    print("=" * 65)
    print("                 RESULTATS GLOBAUX")
    print("=" * 65)

    print(f"Nombre de questions évaluées : {total_questions}")
    print(f"Hit@{K} : {hit_at_k:.4f} ({hit_at_k * 100:.2f}%)")
    print(f"MRR : {mrr:.4f} ({mrr * 100:.2f}%)")
    print(f"Precision@{K} : {precision_at_k:.4f} ({precision_at_k * 100:.2f}%)")
    print(f"Recall@{K} : {recall_at_k:.4f} ({recall_at_k * 100:.2f}%)")

    print("=" * 65)


if __name__ == "__main__":
    main()

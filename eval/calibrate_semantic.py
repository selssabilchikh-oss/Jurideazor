
import json
import sys
import numpy as np
from pathlib import Path

# Project root
BASE = Path(__file__).resolve().parents[1]

# Import the semantic model and FAISS index
sys.path.insert(0, str(BASE / "src" / "search"))
from semantic import model, index, arts

# Calibration dataset
CALIBRATION_FILE = BASE / "eval" / "calibration.json"

with open(CALIBRATION_FILE, encoding="utf-8") as f:
    questions = json.load(f)


def get_top1_score(question):
    """Return the best matching article and its cosine similarity score."""
    q_embedding = model.encode(
        [question],
        normalize_embeddings=True
    ).astype("float32")

    scores, ids = index.search(q_embedding, 1)

    article_id = int(ids[0][0])
    score = float(scores[0][0])

    if article_id < 0:
        return None, score

    article = arts[article_id]
    return article, score


# Calculate the top-1 score for each calibration question
results = []

print("\n========== CALIBRATION RESULTS ==========\n")

for item in questions:
    article, score = get_top1_score(item["question"])

    is_real = len(item["articles_reference"]) > 0

    results.append({
        "id": item["id"],
        "type": "IN" if is_real else "HORS",
        "score": score,
        "matched_article": article["numero"] if article else None
    })

    print(
        f'{item["id"]} | '
        f'{"IN-CORPUS" if is_real else "OUT-OF-CORPUS"} | '
        f'Score: {score:.4f} | '
        f'Matched article: {article["numero"] if article else "None"}'
    )


# Separate positive and negative scores
real_scores = [
    r["score"] for r in results if r["type"] == "IN"
]

hors_scores = [
    r["score"] for r in results if r["type"] == "HORS"
]


# Test candidate thresholds
thresholds = np.arange(0.20, 0.901, 0.001)

best_errors = float("inf")
best_thresholds = []

for threshold in thresholds:

    # Real questions rejected by the threshold
    false_rejections = sum(
        score < threshold for score in real_scores
    )

    # Out-of-corpus questions incorrectly accepted
    false_acceptances = sum(
        score >= threshold for score in hors_scores
    )

    total_errors = false_rejections + false_acceptances

    if total_errors < best_errors:
        best_errors = total_errors
        best_thresholds = [threshold]

    elif total_errors == best_errors:
        best_thresholds.append(threshold)


# Select the middle of the best thresholds
best_threshold = float(np.median(best_thresholds))

# Calculate final metrics
false_rejections = sum(
    score < best_threshold for score in real_scores
)

false_acceptances = sum(
    score >= best_threshold for score in hors_scores
)

correct_acceptances = len(real_scores) - false_rejections
correct_rejections = len(hors_scores) - false_acceptances

total = len(results)
accuracy = (total - false_rejections - false_acceptances) / total

print("\n========== OPTIMAL THRESHOLD ==========\n")

print(f"Best threshold:       {best_threshold:.3f}")
print(f"Total errors:         {best_errors}")
print(f"False rejections:     {false_rejections}")
print(f"False acceptances:    {false_acceptances}")
print(f"Correct acceptances:  {correct_acceptances}")
print(f"Correct rejections:   {correct_rejections}")
print(f"Accuracy:             {accuracy:.2%}")

print("\n========== RECOMMENDATION ==========\n")
print(
    f"Recommended THRESHOLD = {best_threshold:.3f}"
)


# Save calibration results
output = {
    "dataset": "calibration.json",
    "total_questions": total,
    "in_corpus": len(real_scores),
    "out_of_corpus": len(hors_scores),
    "threshold_best": round(best_threshold, 3),
    "total_errors": int(best_errors),
    "false_rejections": int(false_rejections),
    "false_acceptances": int(false_acceptances),
    "correct_acceptances": int(correct_acceptances),
    "correct_rejections": int(correct_rejections),
    "accuracy": round(float(accuracy), 4),
    "questions_results": results
}

OUTPUT_FILE = BASE / "eval" / "semantic_calibration.json"

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=4)

print(f"\nResults saved to: {OUTPUT_FILE}")
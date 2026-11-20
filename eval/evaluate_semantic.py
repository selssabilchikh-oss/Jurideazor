# eval/evaluate_semantic.py
import json
import re
import sys
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]          
sys.path.insert(0, str(BASE / "src" / "search"))    

from semantic import model, index, arts, THRESHOLD

QUESTIONS_PATH = BASE / "eval" / "questions.json"
OUTPUT_PATH = BASE / "eval" / "semantic_evaluation.json"
K = 5


def normalize_article(numero):
    return re.sub(r"\s+", "", str(numero).lower().strip())


def search_raw(question, k=K):
    """Top-k articles with their scores, WITHOUT the refusal threshold."""
    v = model.encode([question], normalize_embeddings=True).astype("float32")
    scores, ids = index.search(v, min(k, index.ntotal))
    return [(arts[i]["numero"], float(s)) for s, i in zip(scores[0], ids[0]) if i != -1]


def compute(expected, retrieved):
    exp = {normalize_article(a) for a in expected}
    relevant = [a for a in retrieved if a in exp]
    rr = 0.0
    for rank, a in enumerate(retrieved, start=1):
        if a in exp:
            rr = 1 / rank
            break
    return {
        "hit": 1 if relevant else 0,
        "mrr": rr,
        "precision": len(relevant) / K,
        "recall": len(set(relevant)) / len(exp),
    }


def aggregate(rows):
    n = len(rows)
    if n == 0:
        return None
    return {
        "n": n,
        "hit@5": sum(r["hit"] for r in rows) / n,
        "mrr": sum(r["mrr"] for r in rows) / n,
        "precision@5": sum(r["precision"] for r in rows) / n,
        "recall@5": sum(r["recall"] for r in rows) / n,
    }


def main():
    questions = json.load(open(QUESTIONS_PATH, encoding="utf-8"))

    rows, hors_rows = [], []
    for q in questions:
        results = search_raw(q["question"])
        top1 = results[0][1] if results else 0.0

        if q["niveau"] == "hors":
            hors_rows.append({"id": q["id"], "top1": top1,
                              "top1_article": results[0][0] if results else None})
            continue

        expected = [ref[1] for ref in q["articles_reference"]]
        retrieved = list(dict.fromkeys(normalize_article(n) for n, _ in results))
        m = compute(expected, retrieved)
        m.update({"id": q["id"], "langue": q["langue"], "expected": expected,
                  "retrieved": retrieved, "top1": top1})
        rows.append(m)

        print(f"{q['id']:<4} expected {expected} | got {retrieved} | "
              f"hit {m['hit']} | rr {m['mrr']:.2f} | top1 {top1:.3f}")

    # ---- retrieval metrics -------------------------------------------------
    overall = aggregate(rows)
    by_lang = {lang: aggregate([r for r in rows if r["langue"] == lang])
               for lang in sorted({r["langue"] for r in rows})}

    print("\n" + "=" * 60)
    print(f"SEMANTIC (BGE-M3 + FAISS), {overall['n']} questions")
    print("=" * 60)
    for k, v in overall.items():
        print(f"{k:14}: {v:.4f}" if k != "n" else f"{k:14}: {v}")

    # ---- refusal of out-of-corpus questions --------------------------------
    real_top1 = [r["top1"] for r in rows]
    hors_top1 = [h["top1"] for h in hors_rows]

    print("\nHORS questions:")
    for h in hors_rows:
        print(f"  {h['id']}: top-1 score {h['top1']:.3f} (art. {h['top1_article']})")

    best = None
    if hors_top1:
        # threshold with the fewest errors (real refused + HORS accepted)
        best_err, candidates = 10**9, []
        for t in np.arange(0.20, 0.90, 0.01):
            err = sum(s < t for s in real_top1) + sum(s >= t for s in hors_top1)
            if err < best_err:
                best_err, candidates = err, [t]
            elif err == best_err:
                candidates.append(t)
        best = float(np.median(candidates))

        print(f"\nReal questions top-1: min {min(real_top1):.3f}  mean {np.mean(real_top1):.3f}")
        print(f"HORS questions top-1: max {max(hors_top1):.3f}  mean {np.mean(hors_top1):.3f}")
        for name, t in [("THRESHOLD in semantic.py", THRESHOLD), ("Best threshold", best)]:
            refused = sum(s < t for s in hors_top1)
            false_ref = sum(s < t for s in real_top1)
            print(f"{name} = {t:.2f}: HORS refused {refused}/{len(hors_top1)}, "
                  f"false refusals {false_ref}/{len(real_top1)}")

    # ---- save --------------------------------------------------------------
    evaluation = {
        "method": "Semantic (BGE-M3 + FAISS)", "k": K,
        "global_metrics": overall, "by_language": by_lang,
        "threshold_in_use": THRESHOLD, "threshold_best": best,
        "details": rows, "hors": hors_rows,
    }
    json.dump(evaluation, open(OUTPUT_PATH, "w", encoding="utf-8"),
              ensure_ascii=False, indent=4)

    # ---- ready to paste in docs/recherche.md --------------------------------
    print("\n--- Markdown for recherche.md ---")
    print("| Method | Hit@5 | MRR | Precision@5 | Recall@5 |")
    print("|---|---|---|---|---|")
    print(f"| Semantic | {overall['hit@5']:.2f} | {overall['mrr']:.2f} | "
          f"{overall['precision@5']:.2f} | {overall['recall@5']:.2f} |")
    print("\n| Language | n | Hit@5 | MRR |")
    print("|---|---|---|---|")
    for lang, a in by_lang.items():
        print(f"| {lang} | {a['n']} | {a['hit@5']:.2f} | {a['mrr']:.2f} |")
    print(f"\nResults saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
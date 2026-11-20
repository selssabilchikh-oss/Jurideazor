# Search comparison: BM25 vs semantic search

**Project:** HexaMinds, Jurideazor  
**Week:** 2  
**Authors:** Hadil (BM25), Umm Kaltum (semantic search)  
**Branches:** `feature/bm25`, `feature/embeddings`

---

## 1. Goal

Find out which retrieval method returns the right article of Law 90-11 more often, so we can choose the base of the system. Each method returns the **top-5 articles** for every question.

## 2. Data

| Item | Value |
|---|---|
| Corpus | `data/processed/articles.json` (corrected version of Law 90-11) |
| Number of articles | `<N>` |
| BM25 evaluation questions | 16 questions with reference articles |
| Questions in Arabic text | 5 |
| Out-of-corpus questions (HORS) | `<N>` |

**Note:** The BM25 evaluation file contains 16 evaluated questions, labelled Q01–Q09 and Q11–Q17. Q10 is not present in the supplied evaluation file. The question count above follows the 16 entries actually evaluated.

## 3. Methods

### 3.1 BM25 (`src/search/bm25.py`)

- Library: `rank_bm25` (`BM25Okapi`).
- Tokenization: lowercase, split on words (`\w+`).
- Index: the `contenu` field of each article.
- Output: top-5 articles with their BM25 score.

### 3.2 Semantic search (`src/search/semantic.py`)

- Model: `BAAI/bge-m3` (multilingual, French and Arabic).
- Vector database: FAISS `IndexFlatIP` on normalized vectors (inner product = cosine similarity).
- Output: top-5 articles with their cosine score.
- Refusal: if the top-1 score is below the threshold, the system returns nothing (out of corpus).
- Threshold used: `<to be completed by Umm Kaltum>`.

## 4. Metrics

- **Hit@5:** share of questions for which at least one expected article appears in the top 5.
- **Recall@5:** share of expected reference articles retrieved in the top 5, averaged over questions.
- **MRR (Mean Reciprocal Rank):** average of the reciprocal rank of the first expected article (1 if first, 0.5 if second, and 0 if no expected article appears in the top 5).
- **Precision@5:** share of the five retrieved articles that are expected reference articles, averaged over questions.
- **Refusal rate:** share of HORS questions correctly refused (semantic search only).
- **False refusal rate:** share of real questions refused by mistake.

HORS questions are excluded from Recall@5 and MRR.

## 5. Results

### 5.1 Global results

| Method | Hit@5 | Recall@5 | MRR | Precision@5 |
|---|---:|---:|---:|---:|
| **BM25 (Hadil)** | **0.6875 (68.75%)** | **0.6250 (62.50%)** | **0.4687** | **0.1750 (17.50%)** |
| Semantic (BGE-M3 + FAISS) | `<to be completed>` | `<to be completed>` | `<to be completed>` | `<to be completed>` |

**BM25 interpretation:** BM25 retrieved at least one expected article in the top 5 for 11 out of 16 evaluated questions (Hit@5 = 68.75%). Its average Recall@5 was 62.50%, and its MRR was 0.4687.

### 5.2 BM25 results by question

| Question | Expected article(s) | Retrieved top-5 articles | Hit@5 | Reciprocal rank | Precision@5 | Recall@5 |
|---|---|---|---:|---:|---:|---:|
| Q01 | 33 | 37, 89, 33, 35, 31 | 1 | 0.3333 | 0.2 | 1.0 |
| Q02 | 33 | 56bis2, 73-2, 52ter, 72, 98 | 0 | 0 | 0.0 | 0.0 |
| Q03 | 8, 9, 10, 11 | 11, 13, 12, 8, 12bis | 1 | 1.0 | 0.4 | 0.5 |
| Q04 | 5, 7 | 7, 89, 5, 94, 77 | 1 | 1.0 | 0.4 | 1.0 |
| Q05 | 12, 12 bis | 12, 146bis, 14, 12bis, 89 | 1 | 1.0 | 0.4 | 1.0 |
| Q06 | 6, 7 | 38, 7, 97, 67, 94 | 1 | 0.5 | 0.2 | 0.5 |
| Q07 | 12 | 12bis, 146bis, 12, 66, 139 | 1 | 0.3333 | 0.2 | 1.0 |
| Q08 | 12 | 73-2, 72, 12bis, 18, 89 | 0 | 0 | 0.0 | 0.0 |
| Q09 | 73-2, 73-3, 73-4 | 73, 19, 73-6, 36, 74 | 0 | 0 | 0.0 | 0.0 |
| Q11 | 39, 40, 41 | 50, 56bis3, 46, 55, 27 | 0 | 0 | 0.0 | 0.0 |
| Q12 | 68, 120 | 73-6, 56bis3, 89, 56bis4, 103 | 0 | 0 | 0.0 | 0.0 |
| Q13 | 22 | 22, 31, 21, 23, 13 | 1 | 1.0 | 0.2 | 1.0 |
| Q14 | 31 | 30, 31, 143, 54, 59 | 1 | 0.5 | 0.2 | 1.0 |
| Q15 | 32 | 32, 31, 42, 64, 53 | 1 | 1.0 | 0.2 | 1.0 |
| Q16 | 39 | 131, 39, 72, 41, 34 | 1 | 0.5 | 0.2 | 1.0 |
| Q17 | 84 | 2, 45, 84, 66, 27 | 1 | 0.3333 | 0.2 | 1.0 |

### 5.3 Refusal of out-of-corpus questions (semantic)

| Measure | Value |
|---|---|
| Threshold | `<to be completed by Umm Kaltum>` |
| HORS questions refused | `<to be completed>` |
| Real questions refused by mistake | `<to be completed>` |

### 5.4 Results by question type (to be completed after the two evaluations are aligned)

| Type | BM25 Recall@5 | Semantic Recall@5 |
|---|---:|---:|
| Questions on French text | `<to be calculated>` | `<to be calculated>` |
| Questions on Arabic text | `<to be calculated>` | `<to be calculated>` |

## 6. Examples where the methods disagree

The comparison cannot be completed until the semantic top-5 results are added.

| Question | Reference | BM25 top-5 | Semantic top-5 | Comment |
|---|---|---|---|---|
| `<question>` | Art. `<N>` | `<BM25 result available in semantic comparison>` | `<to be completed>` | `<to be analysed>` |
| `<question>` | Art. `<N>` | `<BM25 result available in semantic comparison>` | `<to be completed>` | `<to be analysed>` |
| `<question>` | Art. `<N>` | `<BM25 result available in semantic comparison>` | `<to be completed>` | `<to be analysed>` |

## 7. Analysis

### 7.1 BM25

- BM25 achieved **Hit@5 = 68.75%**: at least one expected article was present in the top 5 for 11 of the 16 evaluated questions.
- **Recall@5 = 62.50%** means that, on average, BM25 retrieved 62.50% of the expected reference articles.
- **MRR = 0.4687** shows that the first expected article was not consistently ranked near the top. For example, the expected article for Q01 appeared in position 3, while the expected article for Q04 appeared in position 1.
- BM25 retrieved none of the expected articles in the top 5 for Q02, Q08, Q09, Q11 and Q12. These questions should be inspected to understand whether the issue comes from wording, tokenization, article content, or reference annotations.
- BM25 performed well on several questions with at least one expected article ranked first, including Q03, Q04, Q05, Q13 and Q15. However, Q03 retrieved only 2 of its 4 expected articles, and Q06 retrieved 1 of its 2 expected articles.

### 7.2 Semantic search

`<To be completed by Umm Kaltum after adding the semantic evaluation results.>`

### 7.3 Main observation

At this stage, BM25 provides a baseline with **62.50% Recall@5** and **0.4687 MRR** on the 16 evaluated questions. We cannot identify the better retrieval method until the semantic results are entered and both methods are evaluated on the same questions and reference articles.

## 8. Limits

- The BM25 evaluation contains 16 questions, so the figures are indicative and should not be generalized too broadly.
- The supplied BM25 evaluation file has labels Q01–Q09 and Q11–Q17; Q10 is absent and should be checked.
- The quality of retrieval depends on the corrected legal text and the article splitting.
- Arabic text extraction (PDF/OCR) can affect the results on Arabic questions.
- The semantic refusal threshold must be calibrated and evaluated on the real and HORS questions.
- A fair comparison requires both methods to use the same corpus, question set, expected article references, and top-5 cutoff.

## 9. Conclusion and next steps

- **BM25 baseline:** Hit@5 = 68.75%, Recall@5 = 62.50%, MRR = 0.4687, Precision@5 = 17.50%.
- **Best method on our data:** `<to be determined after semantic results are added>`.
- **Proposal for Week 3:** `<to be decided after comparing BM25 and semantic search; hybrid search can then be considered>`.

---

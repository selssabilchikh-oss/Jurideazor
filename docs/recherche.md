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
| Number of articles | 	334 entries: 179 French (172 of Law 90-11 + 7 of Law 22-16) and 155 Arabic (Law 90-11, OCR) |
| Evaluated questions (both methods) | 16 questions with reference articles (Q01-Q09, Q11-Q17) |
| Questions in Arabic | 5 (Q13-Q17) |
| Out-of-corpus questions (HORS) | 4 (Q10, Q18, Q19, Q20) |

Both evaluations use the same 16 questions, the same reference articles and the same top-5 cutoff, so the results can be compared directly. The 4 HORS questions have no reference article: they are excluded from Hit@5, Recall@5, MRR and Precision@5, and are used only to test the refusal threshold of the semantic search.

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
- Threshold: the evaluated run used **0.45**. The calibration suggests **0.53** (see section 5.3). The retrieval metrics do not depend on the threshold.

## 4. Metrics

- **Hit@5:** share of questions for which at least one expected article appears in the top 5.
- **Recall@5:** share of expected reference articles retrieved in the top 5, averaged over questions.
- **MRR (Mean Reciprocal Rank):** average of the reciprocal rank of the first expected article (1 if first, 0.5 if second, and 0 if no expected article appears in the top 5).
- **Precision@5:** share of the five retrieved articles that are expected reference articles, averaged over questions. Most questions have only one or two reference articles, so this value stays low for any method (maximum 0.2 for a question with one reference article).
- **Refusal rate:** share of HORS questions correctly refused (semantic search only).
- **False refusal rate:** share of real questions refused by mistake.

## 5. Results

### 5.1 Global results

| Method | Hit@5 | Recall@5 | MRR | Precision@5 |
|---|---:|---:|---:|---:|
| BM25 (Hadil) | 0.6875 (68.75%) | 0.6250 (62.50%) | 0.4687 | 0.1750 (17.50%) |
| **Semantic (BGE-M3 + FAISS)** | **0.9375 (93.75%)** | **0.8281 (82.81%)** | **0.8646** | **0.2625 (26.25%)** |

**BM25:** at least one expected article in the top 5 for 11 of 16 questions.  
**Semantic:** at least one expected article in the top 5 for 15 of 16 questions. The only miss is Q07.

### 5.2 Results by question

| Question | Expected article(s) | BM25 top-5 | BM25 rank | Semantic top-5 | Semantic rank | Semantic Recall@5 |
|---|---|---|---:|---|---:|---:|
| Q01 | 33 | 37, 89, 33, 35, 31 | 3 | 33, 37, 38, 23, 36 | 1 | 1.00 |
| Q02 | 33 | 56bis2, 73-2, 52ter, 72, 98 | miss | 157, 33, 23, 37, 143 | 2 | 1.00 |
| Q03 | 8, 9, 10, 11 | 11, 13, 12, 8, 12bis | 1 | 8, 9, 10 | 1 | 0.75 |
| Q04 | 5, 7 | 7, 89, 5, 94, 77 | 1 | 7, 157, 120, 75 | 1 | 0.50 |
| Q05 | 12, 12 bis | 12, 146bis, 14, 12bis, 89 | 1 | 12, 12bis, 59, 23, 146bis | 1 | 1.00 |
| Q06 | 6, 7 | 38, 7, 97, 67, 94 | 2 | 7, 6, 8 | 1 | 1.00 |
| Q07 | 12 | 12bis, 146bis, 12, 66, 139 | 3 | 146bis, 12bis, 157, 14, 62 | miss | 0.00 |
| Q08 | 12 | 73-2, 72, 12bis, 18, 89 | miss | 12, 14, 13, 157, 60 | 1 | 1.00 |
| Q09 | 73-2, 73-3, 73-4 | 73, 19, 73-6, 36, 74 | miss | 73-4, 73-5, 5, 50, 6 | 1 | 0.33 |
| Q11 | 39, 40, 41 | 50, 56bis3, 46, 55, 27 | miss | 39, 40, 50, 49, 46 | 1 | 0.67 |
| Q12 | 68, 120 | 73-6, 56bis3, 89, 56bis4, 103 | miss | 68, 120, 72, 19 | 1 | 1.00 |
| Q13 (AR) | 22 | 22, 31, 21, 23, 13 | 1 | 23, 157, 22 | 3 | 1.00 |
| Q14 (AR) | 31 | 30, 31, 143, 54, 59 | 2 | 31, 32, 48 | 1 | 1.00 |
| Q15 (AR) | 32 | 32, 31, 42, 64, 53 | 1 | 32, 31, 80 | 1 | 1.00 |
| Q16 (AR) | 39 | 131, 39, 72, 41, 34 | 2 | 39, 49, 41, 52 | 1 | 1.00 |
| Q17 (AR) | 84 | 2, 45, 84, 66, 27 | 3 | 84, 88, 80 | 1 | 1.00 |

"Rank" is the position of the first expected article in the top 5. Some semantic lists contain fewer than 5 articles because articles with the same number are merged before evaluation.

### 5.3 Refusal of out-of-corpus questions (semantic)

Top-1 cosine scores:

| Group | Questions | Min | Mean | Max |
|---|---|---:|---:|---:|
| Real questions | 16 | 0.541 (Q13) | 0.637 | 0.721 (Q14) |
| HORS questions | 4 | 0.512 (Q19) | 0.553 | 0.595 (Q10) |

| HORS question | Top-1 score | Article returned |
|---|---:|---|
| Q10 (French labour law) | 0.595 | 68 |
| Q18 (minimum wage in Tunisia) | 0.589 | 87 bis |
| Q19 (divorce procedure) | 0.512 | 158 |
| Q20 (retirement pension) | 0.515 | 41 |

| Threshold | HORS refused | Real questions refused by mistake |
|---|---:|---:|
| 0.45 (used in the evaluated run) | 0 / 4 | 0 / 16 |
| 0.53 (best value found by the calibration) | 2 / 4 | 0 / 16 |
| about 0.60 (needed to refuse all 4) | 4 / 4 | 4 / 16 (Q03, Q07, Q08, Q13) |

The two groups overlap: Q10 and Q18 score higher (0.595, 0.589) than four real questions (Q03, Q07, Q08, Q13). No single threshold separates them cleanly.

### 5.4 Results by question language

| Language | n | BM25 Hit@5 | BM25 Recall@5 | BM25 MRR | Semantic Hit@5 | Semantic Recall@5 | Semantic MRR |
|---|---:|---:|---:|---:|---:|---:|---:|
| French (Q01-Q09, Q11, Q12) | 11 | 0.5455 | 0.4545 | 0.3788 | 0.9091 | 0.7500 | 0.8636 |
| Arabic (Q13-Q17) | 5 | 1.0000 | 1.0000 | 0.6667 | 1.0000 | 1.0000 | 0.8667 |

## 6. Examples where the methods disagree

| Question | Reference | BM25 top-5 | Semantic top-5 | Comment |
|---|---|---|---|---|
| Q12 (resignation, notice period) | 68, 120 | 73-6, 56bis3, 89, 56bis4, 103 | 68, 120, 72, 19 | BM25 misses both articles; semantic finds both in ranks 1-2. The question describes a situation (3 years 4 months) rather than quoting the law's words. |
| Q08 (version applicable at the date of facts) | 12 | 73-2, 72, 12bis, 18, 89 | 12, 14, 13, 157, 60 | BM25 is pulled towards dismissal articles; semantic finds article 12 at rank 1. |
| Q11 (paid annual leave) | 39, 40, 41 | 50, 56bis3, 46, 55, 27 | 39, 40, 50, 49, 46 | BM25 misses all three; semantic finds 39 and 40 at ranks 1-2. |
| Q07 (modification of article 12) | 12 | 12bis, 146bis, 12, 66, 139 | 146bis, 12bis, 157, 14, 62 | The only question where BM25 wins: semantic returns related articles (12 bis, 146 bis) but not article 12 itself. |
| Q04 (hygiene and safety) | 5, 7 | 7, 89, 5, 94, 77 | 7, 157, 120, 75 | BM25 finds both articles (Recall 1.0); semantic finds only article 7 (Recall 0.5). |
| Q13 (Arabic, repealed article 22) | 22 | 22, 31, 21, 23, 13 | 23, 157, 22 | BM25 ranks article 22 first; semantic ranks it third. |

## 7. Analysis

### 7.1 BM25

- **Hit@5 = 68.75%**: at least one expected article in the top 5 for 11 of 16 questions.
- **Recall@5 = 62.50%** and **MRR = 0.4687**: the first expected article is often not near the top.
- BM25 retrieved none of the expected articles for Q02, Q08, Q09, Q11 and Q12. These are mostly French questions written as situations or in general terms, where the question words differ from the words of the article.
- BM25 is strong when the question shares exact terms with the article (Q05, Q13, Q15 have the expected article at rank 1).
- BM25 reached Hit@5 = 100% on the 5 Arabic questions. The reason (language of the indexed text) should be checked before drawing conclusions about Arabic.

### 7.2 Semantic search

- **Hit@5 = 93.75%**, **Recall@5 = 82.81%**, **MRR = 0.8646**, **Precision@5 = 26.25%**. Semantic search is higher than BM25 on all four metrics.
- The expected article is at rank 1 for 13 of 16 questions (including all 5 Arabic questions except Q13).
- The gain is largest on French questions: Hit@5 goes from 0.55 (BM25) to 0.91, and MRR from 0.38 to 0.86. The 5 questions that BM25 missed completely (Q02, Q08, Q09, Q11, Q12) are all found by semantic search.
- The one complete miss is Q07, where semantic search returns related articles (12 bis, 146 bis) but not article 12.
- Semantic search also found 1 of 3 expected articles for Q09 (Recall 0.33) and 1 of 2 for Q04 (Recall 0.50), so complete coverage of multi-article questions is still imperfect.
- **Refusal:** the top-1 score alone does not separate out-of-corpus questions. Two HORS questions (Q10 and Q18) score as high as real questions, because they are close to labour law (resignation, minimum wage). The threshold of 0.53 refuses only 2 of 4 HORS questions with no false refusal. Refusing all 4 would also refuse 4 of 16 real questions.

### 7.3 Main observation

On these 16 questions, semantic search (Recall@5 = 82.81%, MRR = 0.8646) is clearly better than BM25 (Recall@5 = 62.50%, MRR = 0.4687), mainly on French questions written as practical situations. BM25 remains better on a few questions with exact legal wording (Q04, Q07, Q13). The refusal of out-of-corpus questions is not solved by the threshold alone.

## 8. Limits

- Only 16 evaluated questions and 4 HORS questions: the figures are indicative and should not be generalized too broadly.
- With 4 HORS questions, the threshold is a first estimate, not a reliable calibration.
- Matching uses the article number only. If several entries of `articles.json` share the same number, they are merged before evaluation, so a result can be counted as correct without checking the text it comes from.
- Precision@5 is limited by the number of reference articles (most questions have only one or two).
- The quality of retrieval depends on the corrected legal text and the article splitting.
- Arabic text extraction (PDF/OCR) can affect the results on Arabic questions.
- Some reference articles are repealed or modified by other texts (for example article 22 in Q13), which are not all in the corpus.

## 9. Conclusion and next steps

- **Best method on our data:** semantic search (BGE-M3 + FAISS), with Hit@5 = 93.75%, Recall@5 = 82.81%, MRR = 0.8646, against 68.75%, 62.50% and 0.4687 for BM25.
- **Refusal:** set `THRESHOLD = 0.53` in `semantic.py`, but add a second check for questions close to labour law (for example a verification of the country and legal domain in the question, or a check by the LLM).
- **Proposal for Week 3:**
  - test a hybrid search combining BM25 and semantic scores, since BM25 finds exact legal wording (Q04, Q07, Q13) where semantic search fails;
  - add more HORS questions, especially ones close to labour law, to calibrate the threshold;
  - check the article-number matching once the ordinances are added to the corpus.

---

*AI used for: writing the structure of this document and the evaluation scripts, which were reviewed and tested by the authors.*

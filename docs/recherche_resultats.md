# Résultats de la recherche (généré par eval/run_eval.py)

Jeu de test : `eval/questions.json` (20 questions). Un article est trouvé si son (texte, numéro) est dans les 5 premiers résultats distincts, en français ou en arabe.

## Vue d'ensemble

| Méthode | Questions | Hit@5 | MRR | Recall@5 | Precision@5 | Hors corpus refusées | Refus à tort |
|---|---|---|---|---|---|---|---|
| bm25 | 16 | 69% | 0.47 | 62% | 18% | 75% | 0% |
| semantic | 16 | 94% | 0.86 | 84% | 28% | 50% | 0% |

## Par niveau

| Méthode | Niveau 1 | Niveau 2 | Niveau 3 |
|---|---|---|---|
| bm25 | Hit@5 86% · MRR 0.62 (n=7) | Hit@5 83% · MRR 0.53 (n=6) | Hit@5 0% · MRR 0.00 (n=3) |
| semantic | Hit@5 100% · MRR 1.00 (n=7) | Hit@5 83% · MRR 0.64 (n=6) | Hit@5 100% · MRR 1.00 (n=3) |

## Par langue de la question

| Méthode | Langue ar | Langue fr |
|---|---|---|
| bm25 | Hit@5 100% · MRR 0.67 (n=5) | Hit@5 55% · MRR 0.38 (n=11) |
| semantic | Hit@5 100% · MRR 0.87 (n=5) | Hit@5 91% · MRR 0.86 (n=11) |

## Détail par question

| Question | Niveau | Langue | Référence | Rang bm25 | Rang semantic |
|---|---|---|---|---|---|
| Q01 | 1 | fr | Loi 90-11 art. 33 | 3 | 1 |
| Q02 | 2 | fr | Loi 90-11 art. 33 | ✘ | 2 |
| Q03 | 1 | fr | Loi 90-11 art. 8, Loi 90-11 art. 9, Loi 90-11 art. 10, Loi 90-11 art. 11 | 1 | 1 |
| Q04 | 2 | fr | Loi 90-11 art. 5, Loi 90-11 art. 7 | 1 | 1 |
| Q05 | 1 | fr | Loi 90-11 art. 12, Loi 90-11 art. 12 bis | 1 | 1 |
| Q06 | 2 | fr | Loi 90-11 art. 6, Loi 90-11 art. 7 | 2 | 1 |
| Q07 | 2 | fr | Loi 90-11 art. 12 | 3 | ✘ |
| Q08 | 3 | fr | Loi 90-11 art. 12 | ✘ | 1 |
| Q09 | 3 | fr | Loi 90-11 art. 73-2, Loi 90-11 art. 73-3, Loi 90-11 art. 73-4 | ✘ | 1 |
| Q10 | hors | fr | aucune (hors corpus) | refusée ✔ | non refusée ✘ |
| Q11 | 1 | fr | Loi 90-11 art. 39, Loi 90-11 art. 40, Loi 90-11 art. 41 | ✘ | 1 |
| Q12 | 3 | fr | Loi 90-11 art. 68, Loi 90-11 art. 120 | ✘ | 1 |
| Q13 | 2 | ar | Loi 90-11 art. 22 | 1 | 3 |
| Q14 | 2 | ar | Loi 90-11 art. 31 | 3 | 1 |
| Q15 | 1 | ar | Loi 90-11 art. 32 | 1 | 1 |
| Q16 | 1 | ar | Loi 90-11 art. 39 | 2 | 1 |
| Q17 | 1 | ar | Loi 90-11 art. 84 | 2 | 1 |
| Q18 | hors | fr | aucune (hors corpus) | non refusée ✘ | non refusée ✘ |
| Q19 | hors | fr | aucune (hors corpus) | refusée ✔ | refusée ✔ |
| Q20 | hors | fr | aucune (hors corpus) | refusée ✔ | refusée ✔ |

Le top-5 de chaque question est dans `eval/resultats/<méthode>.json`.

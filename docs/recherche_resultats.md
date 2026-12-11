# Résultats de la recherche (généré par eval/run_eval.py)

Jeu de test : `eval/questions.json` (32 questions). Un article est trouvé si son (texte, numéro) est dans les 5 premiers résultats distincts, en français ou en arabe.

## Vue d'ensemble

| Méthode | Questions | Hit@5 | MRR | Recall@5 | Precision@5 | Hors corpus refusées | Refus à tort |
|---|---|---|---|---|---|---|---|
| bm25 | 28 | 82% | 0.66 | 77% | 21% | 100% | 14% |
| semantic | 28 | 96% | 0.85 | 89% | 27% | 50% | 0% |
| combined | 28 | 96% | 0.85 | 89% | 27% | 50% | 0% |

## Par niveau

| Méthode | Niveau 1 | Niveau 2 | Niveau 3 | Niveau comparaison | Niveau datée | Niveau multi-étapes |
|---|---|---|---|---|---|---|
| bm25 | Hit@5 86% · MRR 0.60 (n=7) | Hit@5 88% · MRR 0.73 (n=8) | Hit@5 0% · MRR 0.00 (n=3) | Hit@5 100% · MRR 1.00 (n=1) | Hit@5 100% · MRR 0.85 (n=5) | Hit@5 100% · MRR 0.83 (n=4) |
| semantic | Hit@5 100% · MRR 1.00 (n=7) | Hit@5 88% · MRR 0.73 (n=8) | Hit@5 100% · MRR 1.00 (n=3) | Hit@5 100% · MRR 1.00 (n=1) | Hit@5 100% · MRR 0.85 (n=5) | Hit@5 100% · MRR 0.69 (n=4) |
| combined | Hit@5 100% · MRR 1.00 (n=7) | Hit@5 88% · MRR 0.73 (n=8) | Hit@5 100% · MRR 1.00 (n=3) | Hit@5 100% · MRR 1.00 (n=1) | Hit@5 100% · MRR 0.85 (n=5) | Hit@5 100% · MRR 0.69 (n=4) |

## Par langue de la question

| Méthode | Langue ar | Langue fr |
|---|---|---|
| bm25 | Hit@5 100% · MRR 0.77 (n=8) | Hit@5 75% · MRR 0.62 (n=20) |
| semantic | Hit@5 100% · MRR 0.85 (n=8) | Hit@5 95% · MRR 0.85 (n=20) |
| combined | Hit@5 100% · MRR 0.85 (n=8) | Hit@5 95% · MRR 0.85 (n=20) |

## Détail par question

| Question | Niveau | Langue | Référence | Rang bm25 | Rang semantic | Rang combined |
|---|---|---|---|---|---|---|
| Q01 | 1 | fr | Loi 90-11 art. 33 | 3 | 1 | 1 |
| Q02 | 2 | fr | Loi 90-11 art. 33 | ✘ | 2 | 2 |
| Q03 | 1 | fr | Loi 90-11 art. 8, Loi 90-11 art. 9, Loi 90-11 art. 10, Loi 90-11 art. 11 | 1 | 1 | 1 |
| Q04 | 2 | fr | Loi 90-11 art. 5, Loi 90-11 art. 7 | 1 | 1 | 1 |
| Q05 | 1 | fr | Loi 90-11 art. 12, Loi 90-11 art. 12 bis | 1 | 1 | 1 |
| Q06 | 2 | fr | Loi 90-11 art. 6, Loi 90-11 art. 7 | 2 | 1 | 1 |
| Q07 | 2 | fr | Loi 90-11 art. 12 | 3 | ✘ | ✘ |
| Q08 | 3 | fr | Loi 90-11 art. 12 | ✘ | 1 | 1 |
| Q09 | 3 | fr | Loi 90-11 art. 73-2, Loi 90-11 art. 73-3, Loi 90-11 art. 73-4 | ✘ | 1 | 1 |
| Q10 | hors | fr | aucune (hors corpus) | refusée ✔ | non refusée ✘ | non refusée ✘ |
| Q11 | 1 | fr | Loi 90-11 art. 39, Loi 90-11 art. 40, Loi 90-11 art. 41 | ✘ | 1 | 1 |
| Q12 | 3 | fr | Loi 90-11 art. 68, Loi 90-11 art. 120 | ✘ | 1 | 1 |
| Q13 | 2 | ar | Loi 90-11 art. 22 | 1 | 3 | 3 |
| Q14 | 2 | ar | Loi 90-11 art. 31 | 1 | 1 | 1 |
| Q15 | 1 | ar | Loi 90-11 art. 32 | 1 | 1 | 1 |
| Q16 | 1 | ar | Loi 90-11 art. 39 | 2 | 1 | 1 |
| Q17 | 1 | ar | Loi 90-11 art. 84 | 3 | 1 | 1 |
| Q18 | hors | fr | aucune (hors corpus) | refusée ✔ | non refusée ✘ | non refusée ✘ |
| Q19 | hors | fr | aucune (hors corpus) | refusée ✔ | refusée ✔ | refusée ✔ |
| Q20 | hors | fr | aucune (hors corpus) | refusée ✔ | refusée ✔ | refusée ✔ |
| Q21 | datée | fr | Loi 90-11 art. 12 | 1 | 1 | 1 |
| Q22 | multi-étapes | ar | Loi 90-11 art. 12, Loi 90-11 art. 14 | 3 | 2 | 2 |
| Q23 | datée | fr | Loi 90-11 art. 87 bis, Loi 90-11 art. 87 | 1 | 1 | 1 |
| Q24 | multi-étapes | ar | Loi 90-11 art. 68, Loi 90-11 art. 67 | 1 | 1 | 1 |
| Q25 | datée | ar | Loi 90-11 art. 22 | 1 | 1 | 1 |
| Q26 | comparaison | fr | Loi 90-11 art. 101 | 1 | 1 | 1 |
| Q27 | multi-étapes | fr | Loi 90-11 art. 18 | 1 | 4 | 4 |
| Q28 | datée | fr | Loi 90-11 art. 87 bis | 4 | 4 | 4 |
| Q29 | 2 | fr | Loi 90-11 art. 106 | 1 | 1 | 1 |
| Q30 | 2 | fr | Loi 90-11 art. 124 | 1 | 1 | 1 |
| Q31 | datée | fr | Loi 90-11 art. 22, Loi 90-11 art. 31 | 1 | 1 | 1 |
| Q32 | multi-étapes | fr | Loi 90-11 art. 43, Loi 90-11 art. 41 | 1 | 1 | 1 |

Le top-5 de chaque question est dans `eval/resultats/<méthode>.json`.

## Calibration des seuils de refus

Les seuils ont été réévalués sur le jeu de 32 questions (`eval/questions.json`).
Le seuil sémantique est fixé à `0.53`. Le relever au-dessus de `0.598`
permettrait de refuser certaines questions hors corpus (Q10 et Q18), mais
entraînerait aussi le rejet de questions pertinentes, notamment Q05 et Q21
(score maximal de `0.595`) ainsi que Q08 (`0.557`). Les scores des questions
hors corpus et des questions pertinentes se chevauchent donc : un seuil
sémantique unique plus élevé augmenterait les faux refus.

Les seuils BM25 conservés sont `20.09` pour le français et `10.0` pour
l'arabe. Sur ce jeu d'évaluation, BM25 refuse toutes les questions hors
corpus, mais présente également 14 % de refus à tort. Le moteur sémantique
reste plus performant pour la recherche des articles pertinents (Hit@5 de
96 %, contre 82 % pour BM25), sans refus à tort.

Les valeurs actuelles sont donc conservées comme compromis empirique sur ce
jeu de test, et non comme seuils universellement optimaux. Une calibration
plus robuste nécessitera un jeu de validation plus large et indépendant.

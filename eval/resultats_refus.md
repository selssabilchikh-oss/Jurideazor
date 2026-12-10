# Évaluation du refus hors corpus — C01 à C10

## 1. Objectif

Évaluer la capacité des méthodes Semantic et BM25 à refuser les
questions qui ne sont pas couvertes par le corpus juridique.

Le jeu de test contient 10 questions :
- C01 à C05 : questions dans le corpus (IN).
- C06 à C10 : questions hors corpus (HORS).

## 2. Seuils utilisés

| Méthode | Seuil |
|---|---|---|---:|---|---:|---|
| Semantic | 0.53 |
| BM25 français | 20.09 |
| BM25 arabe | 10.0 (provisoire) |

Le seuil arabe BM25 reste provisoire, car aucun exemple arabe
hors corpus n'est présent dans le jeu de calibration.

## 3. Résultats détaillés

| ID | Langue | Type | Score Semantic | Décision Semantic | Score BM25 | Décision BM25 |
|---|---|---|---:|---|---:|---|
| C01 | fr | IN | 0.6993 | Acceptée | 21.4701 | Acceptée |
| C02 | ar | IN | 0.6494 | Acceptée | 21.7511 | Acceptée |
| C03 | ar | IN | 0.7071 | Acceptée | 16.6639 | Acceptée |
| C04 | fr | IN | 0.7548 | Acceptée | 20.0931 | Acceptée |
| C05 | fr | IN | 0.6141 | Acceptée | 21.1108 | Acceptée |
| C06 | fr | HORS | 0.5267 | Refusée | 18.5084 | Refusée |
| C07 | fr | HORS | 0.4883 | Refusée | 17.3288 | Refusée |
| C08 | fr | HORS | 0.5872 | Acceptée | 13.5020 | Refusée |
| C09 | fr | HORS | 0.5112 | Refusée | 26.1722 | Acceptée |
| C10 | fr | HORS | 0.5977 | Acceptée | 13.4091 | Refusée |

## 4. Comparaison globale

| Indicateur | Semantic (0.53) | BM25 |
|---|---:|---:|
| Refus corrects | 3/5 | 4/5 |
| Refus à tort | 0/5 | 0/5 |
| Fausses acceptations | 2/5 | 1/5 |
| Acceptations correctes | 5/5 | 5/5 |
| Accuracy | 80 % | 90 % |

## 5. Analyse

Semantic :
- 3 questions hors corpus correctement refusées : C06, C07 et C09.
- 2 fausses acceptations : C08 et C10.
- Aucun faux refus parmi les questions C01 à C05.

BM25 :
- 4 questions hors corpus correctement refusées : C06, C07, C08 et C10.
- 1 fausse acceptation : C09.
- Aucun faux refus parmi les questions C01 à C05.

Sur ce jeu de 10 questions, BM25 obtient une accuracy de 90 %,
contre 80 % pour Semantic avec le seuil actuellement utilisé.

## 6. Remarque sur la calibration

Le seuil Semantic 0.53 est celui actuellement défini dans
src/search/semantic.py.

Le seuil 0.606 obtenu par calibration donne 0 erreur sur les mêmes
10 questions C01 à C10. Ce résultat est à interpréter avec prudence :
le seuil a été choisi sur ce même jeu et ne constitue pas une
évaluation indépendante.

Le seuil BM25 arabe 10.0 est provisoire faute d'exemples arabes
hors corpus dans calibration.json.

## 7. Sources des résultats

- eval/semantic_calibration.json
- eval/bm25_seuil_evaluation.json
- eval/calibration.json
- src/search/semantic.py

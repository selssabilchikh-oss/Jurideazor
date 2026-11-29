# Comparaison de la recherche : BM25 vs recherche sémantique

**Projet :** HexaMinds, Jurideazor  
**Semaines :** 2 et 3  
**Auteures :** Hadil (BM25), Umm Kaltum (recherche sémantique)  
**Fichiers :** `src/search/bm25.py`, `src/search/semantic.py`, `eval/run_eval.py`, `eval/calibrate_bm25.py`, `eval/calibrate_semantic.py`

---

## 1. Objectif

L'objectif est de comparer deux méthodes de recherche d'articles juridiques, BM25 et la recherche sémantique, afin de déterminer laquelle retrouve le plus efficacement les articles pertinents à partir d'une question en langage naturel.

Chaque méthode renvoie au maximum les 5 premiers articles pour chaque question.

La comparaison porte sur :
- La capacité à retrouver les articles attendus.
- La qualité du classement des résultats.
- Le comportement face aux questions qui ne concernent pas le corpus.
- Les performances selon la langue de la question.

## 2. Données

| Élément | Valeur |
|---|---|
| Corpus | `data/processed/articles.json` |
| Nombre total d'articles | 334 |
| Articles en français | 179 (172 de la loi 90-11 + 7 de la loi 22-16) |
| Articles en arabe | 155 (loi 90-11, OCR) |
| Questions évaluées | 16 questions avec articles de référence |
| Questions en arabe | 5 (Q13-Q17) |
| Questions hors corpus | 4 (Q10, Q18, Q19, Q20) |
| Questions de calibration supplémentaires | 10 (C01-C10) |

Les deux méthodes sont évaluées sur les mêmes 16 questions, les mêmes articles de référence (`eval/questions.json`) et le même nombre maximal de résultats (5). Les chiffres sont donc directement comparables.

Les 4 questions hors corpus ne possèdent pas d'articles de référence dans le corpus. Elles sont exclues du calcul de Hit@5, Recall@5, MRR et Precision@5. Elles servent uniquement à tester la capacité du système à refuser les questions hors périmètre.

Les 10 questions de calibration sont distinctes des questions de l'évaluation initiale.

## 3. Méthodes

### 3.1 BM25 (`src/search/bm25.py`, Hadil)

- **Bibliothèque :** `rank_bm25` (`BM25Okapi`).
- **Normalisation :** passage en minuscules et suppression des accents. Pour l'arabe, suppression des voyelles (harakat) et unification de certaines lettres (أ/إ/آ → ا, ى → ي, ة → ه).
- **Texte indexé :** texte de loi, numéro, chapitre et contenu de chaque article.
- **Indexation par langue :** une question en arabe est recherchée dans les articles arabes ; une question en français dans les articles français.
- **Refus :** si le score du premier résultat est inférieur au seuil, la question est considérée comme hors corpus (seuil de 20,09 en français, calibré sur `eval/calibration.json` ; seuil de 10 en arabe, conservé à titre provisoire faute de questions arabes hors périmètre dans le jeu de calibration).

BM25 repose principalement sur la correspondance entre les mots de la question et les mots présents dans les articles.

### 3.2 Recherche sémantique (`src/search/semantic.py`, Umm Kaltum)

- **Modèle :** `BAAI/bge-m3`, un modèle multilingue prenant en charge notamment le français et l'arabe.
- **Exécution :** modèle exécuté localement.
- **Base vectorielle :** FAISS avec `IndexFlatIP`.
- **Similarité :** les vecteurs sont normalisés ; le produit scalaire correspond donc à la similarité cosinus.
- **Embeddings :** les vecteurs des 334 articles sont calculés et enregistrés dans `data/processed/emb.npy`.
- **Refus :** si le score de similarité du premier résultat est inférieur au seuil (`THRESHOLD`), le système ne renvoie aucun résultat.

Le seuil sémantique a évolué au cours des expérimentations :
- **0,45 :** seuil utilisé lors de l'évaluation initiale.
- **0,53 :** seuil proposé après l'analyse des 4 questions hors corpus de l'évaluation initiale.
- **0,606 :** seuil obtenu lors de la calibration finale sur le jeu indépendant C01-C10.
- **0,60 :** valeur arrondie testée ensuite dans `semantic.py` sur les 20 questions de l'évaluation initiale.

Les mesures de classement (Hit@5, Recall@5, MRR et Precision@5) présentées dans ce rapport sont calculées à partir des résultats de recherche avant application du refus par seuil. Elles ne changent donc pas lorsque le seuil varie. En revanche, le seuil détermine si les résultats sont effectivement acceptés ou refusés.

## 4. Mesures d'évaluation

- **Hit@5 :** proportion des questions pour lesquelles au moins un article attendu apparaît parmi les 5 premiers résultats.
- **Recall@5 :** proportion moyenne des articles de référence retrouvés parmi les 5 premiers résultats.
- **MRR (Mean Reciprocal Rank) :** moyenne de l'inverse du rang du premier article attendu. Par exemple, un article au rang 1 donne 1 ; au rang 2 donne 0,5 ; au rang 3 donne environ 0,33. Si aucun article attendu n'apparaît dans les 5 premiers, le score est 0.
- **Precision@5 :** proportion moyenne des résultats retournés qui correspondent aux articles attendus. Cette valeur dépend du nombre d'articles de référence associés à chaque question.
- **Taux de refus des questions hors corpus :** proportion des questions hors corpus correctement refusées.
- **Refus à tort (False Rejections) :** proportion des questions appartenant réellement au corpus mais refusées par le système.
- **Acceptation à tort (False Acceptances) :** proportion des questions hors corpus acceptées par le système.

**Scripts utilisés :**
- `eval/evaluate_bm25.py` : évaluation de BM25.
- `eval/evaluate_semantic.py` : évaluation de la recherche sémantique.
- `eval/run_eval.py` : évaluation commune des deux méthodes.
- `eval/calibrate_semantic.py` : calibration du seuil sémantique.
- `eval/calibrate_bm25.py` : calibration du seuil BM25 sur `eval/calibration.json`, puis test sur `eval/questions.json` (résultats dans `eval/bm25_seuil_evaluation.json`).

Pour BM25, `run_eval.py` et `evaluate_bm25.py` donnent les mêmes résultats.

## 5. Résultats

### 5.1 Résultats globaux

Les deux méthodes ont été évaluées sur les mêmes 16 questions avec articles de référence.

| Méthode | Hit@5 | Recall@5 | MRR | Precision@5 |
|---|---:|---:|---:|---:|
| BM25 | 0,6875 (68,75 %) | 0,6250 (62,50 %) | 0,4687 | 0,1750 (17,50 %) |
| **Sémantique (BGE-M3 + FAISS)** | **0,9375 (93,75 %)** | **0,8281 (82,81 %)** | **0,8646** | **0,2625 (26,25 %)** |

**BM25 :**
- Au moins un article attendu apparaît dans les 5 premiers résultats pour 11 questions sur 16.
- Le système ne retrouve aucun article attendu pour 5 questions.

**Recherche sémantique :**
- Au moins un article attendu apparaît dans les 5 premiers résultats pour 15 questions sur 16.
- Le seul échec complet est Q07.

La recherche sémantique obtient de meilleurs résultats sur les quatre mesures globales.

### 5.2 Résultats par question

| Question | Article(s) attendu(s) | Top-5 BM25 | Rang BM25 | Top-5 sémantique | Rang sémantique | Recall@5 sémantique |
|---|---|---|---:|---|---:|---:|
| Q01 | 33 | 37, 89, 33, 35, 31 | 3 | 33, 37, 38, 23, 36 | 1 | 1,00 |
| Q02 | 33 | 56 bis 2, 73-2, 52 ter, 72, 98 | — | 157, 33, 23, 37, 143 | 2 | 1,00 |
| Q03 | 8, 9, 10, 11 | 11, 13, 12, 8, 12 bis | 1 | 8, 9, 10 | 1 | 0,75 |
| Q04 | 5, 7 | 7, 89, 5, 94, 77 | 1 | 7, 157, 120, 75 | 1 | 0,50 |
| Q05 | 12, 12 bis | 12, 146 bis, 14, 12 bis, 89 | 1 | 12, 12 bis, 59, 23, 146 bis | 1 | 1,00 |
| Q06 | 6, 7 | 38, 7, 97, 67, 94 | 2 | 7, 6, 8 | 1 | 1,00 |
| Q07 | 12 | 12 bis, 146 bis, 12, 66, 139 | 3 | 146 bis, 12 bis, 157, 14, 62 | — | 0,00 |
| Q08 | 12 | 73-2, 72, 12 bis, 18, 89 | — | 12, 14, 13, 157, 60 | 1 | 1,00 |
| Q09 | 73-2, 73-3, 73-4 | 73, 19, 73-6, 36, 74 | — | 73-4, 73-5, 5, 50, 6 | 1 | 0,33 |
| Q11 | 39, 40, 41 | 50, 56 bis 3, 46, 55, 27 | — | 39, 40, 50, 49, 46 | 1 | 0,67 |
| Q12 | 68, 120 | 73-6, 56 bis 3, 89, 56 bis 4, 103 | — | 68, 120, 72, 19 | 1 | 1,00 |
| Q13 (AR) | 22 | 22, 31, 21, 23, 13 | 1 | 23, 157, 22 | 3 | 1,00 |
| Q14 (AR) | 31 | 30, 31, 143, 54, 59 | 2 | 31, 32, 48 | 1 | 1,00 |
| Q15 (AR) | 32 | 32, 31, 42, 64, 53 | 1 | 32, 31, 80 | 1 | 1,00 |
| Q16 (AR) | 39 | 131, 39, 72, 41, 34 | 2 | 39, 49, 41, 52 | 1 | 1,00 |
| Q17 (AR) | 84 | 2, 45, 84, 66, 27 | 3 | 84, 88, 80 | 1 | 1,00 |

**Remarques :**
- « Rang » représente la position du premier article attendu. Le symbole « — » signifie qu'aucun article attendu n'apparaît dans les 5 premiers résultats.
- Certaines listes sémantiques contiennent moins de 5 articles, car un même article présent en français et en arabe n'est compté qu'une seule fois.
- Pour Q03, la recherche sémantique retourne trois articles attendus sur quatre.
- Pour Q04, elle retourne un article attendu sur deux.
- Pour Q09, elle retourne un article attendu sur trois.

### 5.3 Refus des questions hors corpus : évaluation initiale

Les scores ci-dessous correspondent à la similarité cosinus du premier résultat de la recherche sémantique.

| Groupe | Nombre de questions | Score minimal | Score moyen | Score maximal |
|---|---:|---:|---:|---:|
| Questions réelles | 16 | 0,541 (Q13) | 0,637 | 0,721 (Q14) |
| Questions hors corpus | 4 | 0,512 (Q19) | 0,553 | 0,595 (Q10) |

**Détail des questions hors corpus :**

| Question | Score Top-1 | Article retourné |
|---|---:|---|
| Q10 (droit du travail français) | 0,595 | 68 |
| Q18 (salaire minimum en Tunisie) | 0,589 | 87 bis |
| Q19 (procédure de divorce) | 0,512 | 158 |
| Q20 (pension de retraite) | 0,515 | 41 |

**Comparaison des seuils :**

| Seuil sémantique | Questions hors corpus refusées | Questions réelles refusées à tort |
|---|---:|---:|
| 0,45 (évaluation initiale) | 0 / 4 | 0 / 16 |
| 0,53 (première analyse) | 2 / 4 | 0 / 16 |
| 0,60 (test sur l'évaluation initiale) | 4 / 4 | 5 / 16 |

Avec le seuil 0,53, les questions Q19 et Q20 sont refusées, tandis que Q10 et Q18 sont acceptées.

Avec le seuil 0,60, les quatre questions hors corpus sont refusées. Cependant, cinq questions réelles sont également refusées à tort : Q03, Q05, Q07, Q08 et Q13.

Les scores montrent donc un chevauchement entre les questions réelles et les questions hors corpus. Un seuil plus élevé améliore le refus des questions hors corpus, mais augmente aussi le risque de rejeter des questions juridiques pertinentes.

**Résultats BM25 avant calibration :**

Avec les seuils initiaux (18 en français et 10 en arabe), BM25 refuse correctement 3 questions hors corpus sur 4, sans refuser de question réelle à tort, selon `eval/run_eval.py`. Ces seuils avaient été choisis sur ces mêmes questions : ce résultat est donc optimiste.

**Résultats BM25 après calibration :**

Avec les seuils calibrés (20,09 en français et 10 en arabe à titre provisoire), BM25 refuse correctement les 4 questions hors corpus sur 4 dans `eval/questions.json`. En contrepartie, 3 questions appartenant au périmètre sont refusées à tort : Q05, Q08 et Q09.

La matrice de confusion sur le jeu de test est : **TP = 13, FP = 0, TN = 4, FN = 3** (précision d'acceptation : 100 % ; rappel d'acceptation : 81,25 %). Le seuil français de 20,09 est choisi en maximisant la balanced accuracy sur les exemples français de `eval/calibration.json` (0,90 sur 8 exemples : 3 positifs et 5 négatifs ; C09 reste accepté à tort). Les questions de `eval/questions.json` n'ont pas servi à choisir ce seuil.

Le seuil arabe de 10 reste provisoire : le jeu `eval/calibration.json` contient 2 questions arabes dans le périmètre et aucune question arabe hors périmètre. Le détail reproductible est généré par `python eval/calibrate_bm25.py` dans `eval/bm25_seuil_evaluation.json`.

### 5.4 Résultats par langue de la question

| Langue | n | BM25 Hit@5 | BM25 Recall@5 | BM25 MRR | Sém. Hit@5 | Sém. Recall@5 | Sém. MRR |
|---|---:|---:|---:|---:|---:|---:|---:|
| Français (Q01-Q09, Q11, Q12) | 11 | 0,5455 | 0,4545 | 0,3788 | 0,9091 | 0,7500 | 0,8636 |
| Arabe (Q13-Q17) | 5 | 1,0000 | 1,0000 | 0,6667 | 1,0000 | 1,0000 | 0,8667 |

Les deux méthodes obtiennent un Hit@5 de 100 % sur les cinq questions arabes. Toutefois, la recherche sémantique obtient un MRR plus élevé, ce qui signifie qu'elle classe généralement les articles attendus plus haut.

En français, la recherche sémantique présente un avantage important sur les trois mesures : Hit@5, Recall@5 et MRR.

Ces résultats doivent être interprétés avec prudence, car le nombre de questions arabes reste limité à cinq.

### 5.5 Nouvelle calibration du seuil sémantique

Une nouvelle calibration a été réalisée à partir du fichier `eval/calibration.json`.

Ce fichier contient 10 nouvelles questions, distinctes des questions de l'évaluation initiale :

- 5 questions appartenant au corpus (IN-CORPUS), avec des articles de référence.
- 5 questions hors corpus (OUT-OF-CORPUS), sans articles de référence dans le corpus.

Pour chaque question, le score de similarité cosinus du premier article retourné (Top-1) a été calculé après la mise à jour du corpus et le recalcul des embeddings.

**Résultats de la calibration finale :**

| ID | Type | Score Top-1 | Article retourné |
|---|---|---:|---|
| C01 | IN-CORPUS | 0,6993 | 15 |
| C02 | IN-CORPUS | 0,6494 | 87 |
| C03 | IN-CORPUS | 0,7071 | 27 |
| C04 | IN-CORPUS | 0,7548 | 73 |
| C05 | IN-CORPUS | 0,6141 | 66 |
| C06 | OUT-OF-CORPUS | 0,5267 | 41 |
| C07 | OUT-OF-CORPUS | 0,4883 | 158 |
| C08 | OUT-OF-CORPUS | 0,5872 | 88 |
| C09 | OUT-OF-CORPUS | 0,5112 | 52 ter |
| C10 | OUT-OF-CORPUS | 0,5977 | 72 |

**Comparaison des seuils sur le jeu indépendant C01-C10 :**

La règle appliquée est la suivante : un résultat est refusé si son score Top-1 est inférieur au seuil.

| ID | Type | Score Top-1 | Décision à 0,53 | Décision à 0,606 |
|---|---|---:|---|---|
| C01 | IN-CORPUS | 0,6993 | Acceptée | Acceptée |
| C02 | IN-CORPUS | 0,6494 | Acceptée | Acceptée |
| C03 | IN-CORPUS | 0,7071 | Acceptée | Acceptée |
| C04 | IN-CORPUS | 0,7548 | Acceptée | Acceptée |
| C05 | IN-CORPUS | 0,6141 | Acceptée | Acceptée |
| C06 | OUT-OF-CORPUS | 0,5267 | Refusée | Refusée |
| C07 | OUT-OF-CORPUS | 0,4883 | Refusée | Refusée |
| C08 | OUT-OF-CORPUS | 0,5872 | Acceptée | Refusée |
| C09 | OUT-OF-CORPUS | 0,5112 | Refusée | Refusée |
| C10 | OUT-OF-CORPUS | 0,5977 | Acceptée | Refusée |

**Bilan comparatif :**

| Seuil | Refus corrects (sur 5 hors corpus) | Refus à tort (sur 5 in-corpus) |
|---|---:|---:|
| 0,53 | 3 / 5 | 0 / 5 |
| 0,606 | 5 / 5 | 0 / 5 |

Avec le seuil 0,53, trois questions hors corpus sont correctement refusées : C06, C07 et C09. Avec le seuil 0,606, les cinq questions hors corpus sont refusées, sans aucun refus à tort parmi les questions in-corpus.

Le seuil final de calibration est **0,606**. Il permet de séparer les deux groupes sur les 10 questions de calibration : les cinq questions appartenant au corpus sont acceptées et les cinq questions hors corpus sont refusées.

Le score hors corpus le plus élevé est celui de C10 (0,5977), tandis que le score in-corpus le plus faible est celui de C05 (0,6141). Le seuil 0,606 se situe entre ces deux valeurs.

| Métrique | Résultat avec le seuil 0,606 |
|---|---:|
| Nombre total de questions | 10 |
| Questions correctement acceptées | 5 / 5 |
| Questions correctement rejetées | 5 / 5 |
| False Rejections | 0 |
| False Acceptances | 0 |
| Total Errors | 0 |
| Accuracy sur l'échantillon de calibration | 100 % |

Après la fusion finale du texte arabe relu (embeddings recalculés sur 337 articles), la calibration donne 0,606, toujours sans erreur sur C01-C10. Les mesures de classement de la recherche sémantique sont inchangées ; pour BM25, le MRR passe de 0,47 à 0,50 grâce au texte arabe relu (Q14 passe du rang 3 au rang 1). Les chiffres à jour sont dans `docs/recherche_resultats.md`.

**Vérification sur les questions de l'évaluation initiale :**

Après cette calibration, le seuil a été testé à la valeur arrondie de 0,60 dans `semantic.py`.

| Groupe | Nombre de questions | Résultat avec seuil 0,60 |
|---|---:|---|
| Questions réelles | 16 | 11 acceptées, 5 refusées à tort |
| Questions hors corpus | 4 | 4 refusées correctement |

Les cinq questions réelles refusées à tort sont :

| Question | Score Top-1 |
|---|---:|
| Q03 | 0,588 |
| Q05 | 0,595 |
| Q07 | 0,555 |
| Q08 | 0,557 |
| Q13 | 0,541 |

**Interprétation :**

La calibration a obtenu 100 % de réussite sur son propre échantillon indépendant de 10 questions. Cependant, le test sur les questions de l'évaluation initiale montre que le seuil de 0,60 entraîne cinq refus incorrects sur les 16 questions réelles.

Ce résultat montre que la séparation parfaite observée pendant la calibration ne se généralise pas automatiquement à un autre ensemble de questions. Le seuil 0,606 est donc performant sur le jeu C01-C10, mais doit encore être testé sur un ensemble plus large avant d'être considéré comme définitivement validé.

### 5.6 Synthèse des résultats de refus

| Méthode | Expérience | Seuil | Hors corpus refusées | Questions réelles refusées à tort |
|---|---|---:|---:|---:|
| Sémantique | Première évaluation | 0,45 | 0 / 4 | 0 / 16 |
| Sémantique | Première analyse (retenu) | 0,53 | 2 / 4 | 0 / 16 |
| Sémantique | Calibration finale (C01-C10) | 0,606 | 5 / 5 | 0 / 5 |
| Sémantique | Test sur l'évaluation initiale | 0,60 | 4 / 4 | 5 / 16 |
| BM25 | Seuil initial (fr) | 18 | 3 / 4 | 0 / 16 |
| BM25 | Calibration (C01-C10, fr), test sur Q01-Q20 | 20,09 | 4 / 4 | 3 / 16 |

**Attention :** les résultats de calibration et ceux de l'évaluation initiale proviennent de deux ensembles différents. Ils ne doivent pas être interprétés comme une seule mesure de performance.

## 6. Exemples où les méthodes diffèrent

| Question | Référence | Top-5 BM25 | Top-5 sémantique | Commentaire |
|---|---|---|---|---|
| Q12 (démission, préavis) | 68, 120 | 73-6, 56 bis 3, 89, 56 bis 4, 103 | 68, 120, 72, 19 | BM25 manque les deux articles ; la recherche sémantique les place aux rangs 1 et 2. La question décrit une situation au lieu de reprendre les mots exacts de la loi. |
| Q08 (version applicable à la date des faits) | 12 | 73-2, 72, 12 bis, 18, 89 | 12, 14, 13, 157, 60 | BM25 est attiré par les articles sur le licenciement ; la recherche sémantique trouve l'article 12 au rang 1. |
| Q11 (congé annuel) | 39, 40, 41 | 50, 56 bis 3, 46, 55, 27 | 39, 40, 50, 49, 46 | BM25 ne retrouve aucun des trois articles attendus ; la recherche sémantique retrouve 39 et 40 aux rangs 1 et 2. |
| Q07 (modification de l'article 12) | 12 | 12 bis, 146 bis, 12, 66, 139 | 146 bis, 12 bis, 157, 14, 62 | BM25 retrouve l'article 12 au rang 3 ; la recherche sémantique renvoie des articles voisins, mais pas l'article attendu. |
| Q04 (hygiène et sécurité) | 5, 7 | 7, 89, 5, 94, 77 | 7, 157, 120, 75 | BM25 retrouve les deux articles attendus ; la recherche sémantique ne retrouve que l'article 7. |
| Q13 (arabe, article 22 abrogé) | 22 | 22, 31, 21, 23, 13 | 23, 157, 22 | BM25 classe l'article 22 au premier rang ; la recherche sémantique le classe au troisième rang. |

## 7. Analyse

### 7.1 BM25

- **Hit@5 = 68,75 %** : au moins un article attendu apparaît dans les cinq premiers résultats pour 11 questions sur 16.
- **Recall@5 = 62,50 %** et **MRR = 0,4687** : les articles attendus sont parfois absents ou apparaissent relativement loin dans le classement.
- BM25 ne retrouve aucun article attendu pour Q02, Q08, Q09, Q11 et Q12.
- Cette méthode fonctionne bien lorsque la question reprend les termes exacts de l'article, comme pour Q05, Q13 et Q15.
- BM25 obtient un Hit@5 de 100 % sur les cinq questions en arabe. Ce résultat doit être nuancé : les questions sont peu nombreuses et certaines reprennent directement les termes ou le numéro de l'article.

### 7.2 Recherche sémantique

- **Hit@5 = 93,75 %**, **Recall@5 = 82,81 %**, **MRR = 0,8646** et **Precision@5 = 26,25 %**.
- La recherche sémantique obtient de meilleurs résultats que BM25 sur les quatre mesures globales.
- L'avantage est particulièrement important sur les questions en français : Hit@5 passe de 54,55 % pour BM25 à 90,91 % pour la recherche sémantique.
- Le MRR en français passe de 0,3788 à 0,8636.
- Les questions Q02, Q08, Q09, Q11 et Q12, manquées par BM25, sont retrouvées par la recherche sémantique.
- Le seul échec complet est Q07 : l'article 12 n'apparaît pas dans les cinq premiers résultats.
- Pour les questions qui nécessitent plusieurs articles, la couverture n'est pas toujours complète : un article sur trois pour Q09 et un article sur deux pour Q04.

La recherche sémantique est donc plus performante pour retrouver des articles à partir de questions formulées avec des mots différents de ceux utilisés dans le texte juridique.

### 7.3 Analyse du seuil de refus

Les expérimentations montrent que le choix du seuil représente un compromis entre deux objectifs :

1. Refuser les questions qui ne concernent pas le corpus.
2. Éviter de refuser les questions juridiques pertinentes.

Sur le jeu initial Q01-Q20, le seuil 0,53 ne refuse que 2 questions hors corpus sur 4, mais ne refuse aucune question réelle à tort.

Sur ce même jeu initial, le seuil 0,60 refuse les 4 questions hors corpus, mais rejette également 5 questions réelles sur 16.

Sur le jeu indépendant C01-C10, la comparaison donne un résultat différent : le seuil 0,53 refuse correctement 3 questions hors corpus sur 5, tandis que le seuil 0,606 en refuse 5 sur 5. Aucun des deux seuils ne refuse à tort une question in-corpus sur ce jeu.

La calibration indépendante a donc obtenu 100 % de réussite avec le seuil 0,606 sur ses 10 questions. Cependant, le test sur l'évaluation initiale révèle que cette performance ne garantit pas une bonne généralisation à d'autres questions.

Il est donc préférable de ne pas augmenter le seuil uniquement pour obtenir un taux de refus plus élevé, car cela peut empêcher de retrouver des articles pertinents.

Le même compromis apparaît pour BM25 : le seuil calibré de 20,09 refuse les 4 questions hors corpus, mais aussi 3 questions réelles sur 16 (Q05, Q08, Q09), contre 0 avec le seuil initial de 18.

### 7.4 Observation principale

Sur les 16 questions évaluées, la recherche sémantique est nettement meilleure que BM25 pour retrouver et classer les articles pertinents.

BM25 reste intéressant pour les recherches basées sur des mots-clés précis et des formulations proches du texte de loi.

Les deux méthodes présentent donc des avantages complémentaires. Une recherche hybride pourrait permettre de combiner la correspondance lexicale de BM25 et la compréhension sémantique de BGE-M3.

## 8. Limites

- Le nombre de questions reste limité : 16 questions pour l'évaluation principale et 10 questions supplémentaires pour la calibration.
- Le jeu `eval/calibration.json` contient 5 questions hors corpus en français et aucune en arabe ; le seuil BM25 arabe de 10 reste donc provisoire.
- Les résultats ne garantissent pas les mêmes performances sur de nouvelles questions.
- La calibration a obtenu 100 % de réussite sur son échantillon, mais le test sur l'évaluation initiale montre que le seuil candidat de 0,606 peut provoquer des refus incorrects lorsqu'il est approché par la valeur 0,60.
- Les questions hors corpus proches du droit du travail sont difficiles à distinguer des questions appartenant réellement au corpus.
- La Precision@5 reste limitée par le nombre d'articles de référence, souvent égal à un ou deux par question.
- La qualité de la recherche dépend de la qualité du texte extrait et du découpage des articles.
- Pour les articles en arabe, la qualité de l'OCR peut influencer les résultats.
- Certains articles de référence peuvent être abrogés ou modifiés par des textes qui ne sont pas encore intégrés au corpus, par exemple l'article 22 pour Q13.
- L'évaluation ne couvre pas encore les 30 questions prévues dans le cahier des charges.

## 9. Conclusion et perspectives

### 9.1 Conclusion

Les résultats montrent que la recherche sémantique basée sur BGE-M3 et FAISS est plus performante que BM25 sur les 16 questions évaluées.

| Mesure | BM25 | Recherche sémantique |
|---|---:|---:|
| Hit@5 | 68,75 % | **93,75 %** |
| Recall@5 | 62,50 % | **82,81 %** |
| MRR | 0,4687 | **0,8646** |
| Precision@5 | 17,50 % | **26,25 %** |

La recherche sémantique est particulièrement efficace lorsque les questions sont formulées sous forme de situations concrètes et ne reprennent pas exactement le vocabulaire des articles juridiques.

**Méthode privilégiée :** la recherche sémantique (BGE-M3 + FAISS), compte tenu de ses meilleurs résultats sur les quatre mesures.

### 9.2 Décision concernant le seuil sémantique

La calibration finale sur le jeu indépendant C01-C10 donne un seuil de **0,606**, avec zéro erreur sur les 10 questions.

Cependant, le test à 0,60 sur l'évaluation initiale a montré :
- 4 questions hors corpus correctement refusées sur 4.
- 5 questions réelles refusées à tort sur 16.

Le seuil 0,606 est donc performant sur le jeu de calibration, mais il n'est pas encore validé pour une utilisation définitive sur des questions nouvelles.

**Décision provisoire :** le seuil 0,53 est conservé dans `semantic.py`. Il a été choisi sur les 4 questions hors corpus du jeu de test (Q10, Q18, Q19, Q20) : son taux de refus de 2 / 4 est donc optimiste. La recherche sémantique est la méthode utilisée par le système, et refuser à tort une question juridique pertinente (5 sur 16 avec 0,60) est plus coûteux qu'accepter une question hors corpus proche du droit du travail, qui pourra être écartée à l'étape suivante (vérification du périmètre par le modèle de langage). Le seuil sera revu quand le jeu de calibration sera plus grand.

**Seuil BM25 :** BM25 n'est pas la méthode retenue ; le seuil calibré de 20,09 est conservé dans `bm25.py` pour la comparaison, car il a été choisi sans utiliser les questions de test.

### 9.3 Travaux futurs

- Augmenter le jeu d'évaluation pour atteindre au moins 30 questions.
- Ajouter davantage de questions hors corpus, notamment des questions proches du droit du travail mais relevant d'autres législations ou domaines.
- Tester le seuil candidat sur un nouvel ensemble indépendant de questions.
- Étudier une méthode de détection du périmètre juridique en complément du seuil de similarité.
- Tester une recherche hybride combinant BM25 et BGE-M3.
- Améliorer le traitement des questions qui nécessitent plusieurs articles.
- Vérifier les numéros et les versions des articles lors de l'intégration de nouvelles lois et ordonnances.
- Améliorer et vérifier la qualité de l'OCR pour les articles en arabe.

**Conclusion générale :** la recherche sémantique constitue actuellement la meilleure base pour la recherche juridique dans Jurideazor. Le travail restant concerne principalement l'amélioration du refus des questions hors corpus, la validation du seuil et l'élargissement du jeu d'évaluation.

*IA utilisée : aide à la structure de ce document, aux scripts d'évaluation et à la traduction en français ; résultats relus et vérifiés par l'équipe.*
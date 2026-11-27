# Comparaison de la recherche : BM25 vs recherche sémantique

**Projet :** HexaMinds, Jurideazor  
**Semaine :** 2  
**Auteures :** Hadil (BM25), Umm Kaltum (recherche sémantique)  
**Branches :** `feature/bm25`, `feature/embeddings`

---

## 1. Objectif

Savoir quelle méthode de recherche retrouve le plus souvent le bon article, pour choisir la base du système. Chaque méthode renvoie les **5 premiers articles** pour chaque question.

## 2. Données

| Élément | Valeur |
|---|---|
| Corpus | `data/processed/articles.json` |
| Nombre d'articles | 334 : 179 en français (172 de la loi 90-11 + 7 de la loi 22-16) et 155 en arabe (loi 90-11, OCR) |
| Questions évaluées (les deux méthodes) | 16 questions avec articles de référence (Q01-Q09, Q11-Q17) |
| Questions en arabe | 5 (Q13-Q17) |
| Questions hors corpus | 4 (Q10, Q18, Q19, Q20) |

Les deux méthodes sont évaluées sur les mêmes 16 questions, les mêmes articles de référence (`eval/questions.json`) et le même seuil de 5 résultats : les chiffres sont directement comparables. Les 4 questions hors corpus n'ont pas d'article de référence : elles sont exclues de Hit@5, Recall@5, MRR et Precision@5, et servent uniquement à tester le refus.

## 3. Méthodes

### 3.1 BM25 (`src/search/bm25.py`, Hadil)

- Bibliothèque : `rank_bm25` (`BM25Okapi`).
- Normalisation : minuscules, suppression des accents ; pour l'arabe, suppression des voyelles (harakat) et unification des lettres (أ/إ/آ → ا, ى → ي, ة → ه).
- Texte indexé : texte de loi, numéro, chapitre et contenu de chaque article.
- Un index par langue : une question en arabe est cherchée dans les articles arabes, une question en français dans les articles français.
- Refus : si le score du 1er résultat est inférieur au seuil (20,09 en français, 10 en arabe), la question est jugée hors corpus. Le seuil français est calibré sur `eval/calibration.json` ; le seuil arabe reste provisoire faute de questions arabes hors périmètre dans ce fichier.

### 3.2 Recherche sémantique (`src/search/semantic.py`, Umm Kaltum)

- Modèle : `BAAI/bge-m3` (multilingue, français et arabe), exécuté localement.
- Base vectorielle : FAISS `IndexFlatIP` sur des vecteurs normalisés (produit scalaire = similarité cosinus).
- Vecteurs des 334 articles calculés une fois et enregistrés dans `data/processed/emb.npy`.
- Refus : si le score du 1er résultat est inférieur au seuil, le système ne renvoie rien.
- Seuil : l'évaluation a été faite avec **0,45** ; la calibration propose **0,53** (section 5.3). Les mesures de recherche (Hit@5, MRR…) ne dépendent pas du seuil.

## 4. Mesures

- **Hit@5** : part des questions pour lesquelles au moins un article attendu est dans les 5 premiers résultats.
- **Recall@5** : part des articles de référence retrouvés dans les 5 premiers, en moyenne par question.
- **MRR (Mean Reciprocal Rank)** : moyenne de 1 / rang du premier article attendu (1 s'il est 1er, 0,5 s'il est 2e, 0 s'il n'est pas dans les 5 premiers).
- **Precision@5** : part des 5 résultats qui sont des articles attendus, en moyenne. La plupart des questions n'ont qu'un ou deux articles de référence : cette valeur reste basse pour toute méthode (maximum 0,2 pour une question à un seul article).
- **Taux de refus** : part des questions hors corpus correctement refusées.
- **Refus à tort** : part des questions réelles refusées par erreur.

Scripts : `eval/evaluate_bm25.py` (Hadil), `eval/evaluate_semantic.py` (Umm Kaltum) et `eval/run_eval.py` (évaluation commune des deux méthodes). Pour BM25, `run_eval.py` et `evaluate_bm25.py` donnent les mêmes chiffres.

## 5. Résultats

### 5.1 Résultats globaux

| Méthode | Hit@5 | Recall@5 | MRR | Precision@5 |
|---|---:|---:|---:|---:|
| BM25 | 0,6875 (68,75 %) | 0,6250 (62,50 %) | 0,4687 | 0,1750 (17,50 %) |
| **Sémantique (BGE-M3 + FAISS)** | **0,9375 (93,75 %)** | **0,8281 (82,81 %)** | **0,8646** | **0,2625 (26,25 %)** |

**BM25 :** au moins un article attendu dans les 5 premiers pour 11 questions sur 16.  
**Sémantique :** au moins un article attendu dans les 5 premiers pour 15 questions sur 16. Le seul échec est Q07.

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

« Rang » : position du premier article attendu (— : absent des 5 premiers). Certaines listes sémantiques ont moins de 5 articles, car un même article présent en français et en arabe n'est compté qu'une fois.

### 5.3 Refus des questions hors corpus

**Recherche sémantique** — score cosinus du 1er résultat :

| Groupe | Questions | Min | Moyenne | Max |
|---|---|---:|---:|---:|
| Questions réelles | 16 | 0,541 (Q13) | 0,637 | 0,721 (Q14) |
| Questions hors corpus | 4 | 0,512 (Q19) | 0,553 | 0,595 (Q10) |

| Question hors corpus | Score du 1er résultat | Article renvoyé |
|---|---:|---|
| Q10 (droit du travail français) | 0,595 | 68 |
| Q18 (salaire minimum en Tunisie) | 0,589 | 87 bis |
| Q19 (procédure de divorce) | 0,512 | 158 |
| Q20 (pension de retraite) | 0,515 | 41 |

| Seuil sémantique | Hors corpus refusées | Questions réelles refusées à tort |
|---|---:|---:|
| 0,45 (utilisé pour l'évaluation) | 0 / 4 | 0 / 16 |
| 0,53 (meilleure valeur trouvée) | 2 / 4 | 0 / 16 |
| environ 0,60 (pour refuser les 4) | 4 / 4 | 4 / 16 (Q03, Q07, Q08, Q13) |

**BM25 après calibration** (seuil 20,09 en français, 10 en arabe) : sur `eval/questions.json`, 4 / 4 questions hors corpus sont refusées, mais 3 / 16 questions dans le périmètre sont également refusées (Q05, Q08 et Q09). Le seuil français est choisi en maximisant la balanced accuracy sur les exemples français de calibration : 0,90 sur 8 exemples (3 positifs, 5 négatifs). Sur le jeu de test, la matrice est TP=13, FP=0, TN=4, FN=3 (précision d’acceptation : 100 %, rappel d’acceptation : 81,25 %). Le cas C09 reste un faux positif pendant la calibration : sa question sur les cotisations de sécurité sociale obtient un score élevé.

Le seuil arabe n'est pas calibrable avec le jeu actuel : `calibration.json` contient 2 questions arabes dans le périmètre et aucune question arabe hors périmètre. Le seuil de 10 est donc conservé à titre provisoire ; il ne doit pas être présenté comme validé. Le détail reproductible est généré par `python eval/calibrate_bm25.py` dans `eval/bm25_seuil_evaluation.json`.

Dans les deux méthodes, les deux groupes se chevauchent : Q10 et Q18 obtiennent un score aussi élevé que des questions réelles, car elles sont proches du droit du travail (démission, salaire minimum). Aucun seuil ne les sépare parfaitement. Les seuils ont été choisis sur ces mêmes questions : les taux de refus sont donc optimistes.

### 5.4 Résultats par langue de la question

| Langue | n | BM25 Hit@5 | BM25 Recall@5 | BM25 MRR | Sém. Hit@5 | Sém. Recall@5 | Sém. MRR |
|---|---:|---:|---:|---:|---:|---:|---:|
| Français (Q01-Q09, Q11, Q12) | 11 | 0,5455 | 0,4545 | 0,3788 | 0,9091 | 0,7500 | 0,8636 |
| Arabe (Q13-Q17) | 5 | 1,0000 | 1,0000 | 0,6667 | 1,0000 | 1,0000 | 0,8667 |

## 6. Exemples où les méthodes diffèrent

| Question | Référence | Top-5 BM25 | Top-5 sémantique | Commentaire |
|---|---|---|---|---|
| Q12 (démission, préavis) | 68, 120 | 73-6, 56 bis 3, 89, 56 bis 4, 103 | 68, 120, 72, 19 | BM25 manque les deux articles ; la recherche sémantique les place aux rangs 1 et 2. La question décrit une situation (3 ans et 4 mois) au lieu de reprendre les mots de la loi. |
| Q08 (version applicable à la date des faits) | 12 | 73-2, 72, 12 bis, 18, 89 | 12, 14, 13, 157, 60 | BM25 est attiré par les articles sur le licenciement ; la recherche sémantique trouve l'article 12 au rang 1. |
| Q11 (congé annuel) | 39, 40, 41 | 50, 56 bis 3, 46, 55, 27 | 39, 40, 50, 49, 46 | BM25 manque les trois articles ; la recherche sémantique trouve 39 et 40 aux rangs 1 et 2. |
| Q07 (modification de l'article 12) | 12 | 12 bis, 146 bis, 12, 66, 139 | 146 bis, 12 bis, 157, 14, 62 | Seule question où BM25 gagne : la recherche sémantique renvoie des articles voisins (12 bis, 146 bis), mais pas l'article 12. |
| Q04 (hygiène et sécurité) | 5, 7 | 7, 89, 5, 94, 77 | 7, 157, 120, 75 | BM25 trouve les deux articles (Recall 1,0) ; la recherche sémantique ne trouve que l'article 7 (Recall 0,5). |
| Q13 (arabe, article 22 abrogé) | 22 | 22, 31, 21, 23, 13 | 23, 157, 22 | BM25 classe l'article 22 en 1er ; la recherche sémantique en 3e. |

## 7. Analyse

### 7.1 BM25

- **Hit@5 = 68,75 %** : au moins un article attendu dans les 5 premiers pour 11 questions sur 16.
- **Recall@5 = 62,50 %** et **MRR = 0,4687** : le premier article attendu est souvent loin du haut de la liste.
- BM25 ne retrouve aucun article attendu pour Q02, Q08, Q09, Q11 et Q12 : surtout des questions en français formulées comme des situations ou en termes généraux, dont les mots diffèrent de ceux de l'article.
- BM25 est fort quand la question reprend les termes exacts de l'article (Q05, Q13, Q15 : article attendu au rang 1).
- Hit@5 = 100 % sur les 5 questions en arabe. Ces questions sont courtes et reprennent les mots de l'article (et Q13 cite même le numéro « المادة 22 », qui est indexé) : ce résultat ne doit pas être généralisé à l'arabe.

### 7.2 Recherche sémantique

- **Hit@5 = 93,75 %**, **Recall@5 = 82,81 %**, **MRR = 0,8646**, **Precision@5 = 26,25 %** : meilleure que BM25 sur les quatre mesures.
- L'article attendu est au rang 1 pour 13 questions sur 16 (dont toutes les questions arabes sauf Q13).
- Le gain est le plus fort sur les questions en français : Hit@5 passe de 0,55 (BM25) à 0,91, et le MRR de 0,38 à 0,86. Les 5 questions complètement manquées par BM25 (Q02, Q08, Q09, Q11, Q12) sont toutes trouvées.
- Seul échec complet : Q07, où des articles voisins (12 bis, 146 bis) sont renvoyés à la place de l'article 12.
- Pour les questions à plusieurs articles, la couverture reste incomplète : 1 article sur 3 pour Q09 (Recall 0,33), 1 sur 2 pour Q04 (Recall 0,50).
- **Refus :** le score du 1er résultat ne suffit pas à reconnaître une question hors corpus. Avec 0,53, 2 questions hors corpus sur 4 sont refusées, sans refus à tort ; refuser les 4 ferait aussi refuser 4 questions réelles sur 16.

### 7.3 Observation principale

Sur ces 16 questions, la recherche sémantique (Recall@5 = 82,81 %, MRR = 0,8646) est nettement meilleure que BM25 (Recall@5 = 62,50 %, MRR = 0,4687), surtout sur les questions en français formulées comme des cas pratiques. BM25 reste meilleur sur quelques questions qui reprennent la formulation exacte de la loi (Q04, Q07, Q13). Le refus des questions hors corpus n'est pas résolu par un seuil seul, pour aucune des deux méthodes.

## 8. Limites

- Seulement 16 questions évaluées et 4 questions hors corpus : les chiffres sont indicatifs.
- Le jeu `calibration.json` ne contient que 5 questions hors corpus en français et aucune en arabe ; les seuils restent donc une première estimation. Sur le jeu de test, le seuil français plus strict améliore le refus des questions hors corpus, au prix de faux refus (Q05, Q08, Q09).
- La correspondance se fait sur le texte de loi et le numéro d'article : un article est compté comme trouvé en français ou en arabe.
- La Precision@5 est limitée par le nombre d'articles de référence (un ou deux pour la plupart des questions).
- La qualité de la recherche dépend du texte corrigé et du découpage en articles ; en arabe, de la qualité de l'OCR (3 articles manquants, erreurs de chiffres).
- Certains articles de référence sont abrogés ou modifiés par des textes qui ne sont pas encore dans le corpus (par exemple l'article 22 pour Q13, abrogé par l'ordonnance 97-03).

## 9. Conclusion et suite

- **Méthode retenue :** la recherche sémantique (BGE-M3 + FAISS), avec Hit@5 = 93,75 %, Recall@5 = 82,81 %, MRR = 0,8646, contre 68,75 %, 62,50 % et 0,4687 pour BM25.
- **Refus :** `THRESHOLD = 0,53` dans `semantic.py`, complété par une seconde vérification pour les questions proches du droit du travail (pays et domaine juridique de la question, ou vérification par le modèle de langage à l'étape de réponse).
- **Pour la suite :**
  - tester une recherche hybride combinant les scores BM25 et sémantique, car BM25 trouve la formulation exacte là où la recherche sémantique échoue (Q04, Q07, Q13) ;
  - ajouter des questions hors corpus, surtout proches du droit du travail, pour calibrer le seuil ;
  - atteindre au moins 30 questions (cahier des charges) ;
  - vérifier la correspondance des numéros d'articles quand les ordonnances seront ajoutées au corpus.

---

*IA utilisée : aide à la structure de ce document, aux scripts d'évaluation et à la traduction en français ; résultats relus et vérifiés par l'équipe.*

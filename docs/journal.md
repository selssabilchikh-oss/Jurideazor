# Journal de bord — HexaMinds (Jurideazor)

## Semaine 1 — du 10/11 au 13/11/2026

### Organisation
- Création du dépôt GitHub et invitation des 6 membres
- Règle de travail : une branche par tâche + Pull Request, revue par la cheffe de projet
- Structure des dossiers, `.gitignore` (clé API et PDF exclus), `requirements.txt`
- Répartition des tâches de la semaine entre les 6 membres

### Travail réalisé
| Membre | Tâche | État |
|---|---|---|
| Selssabil | Mission + question-test, organisation Git, revue des PR | ✅ PR #1, #5 |
| Ikram | Texte de la loi 90-11 depuis WIPO Lex, nettoyage | ✅ PR #2 |
| Nada | Collecte automatique de numéros du JORADP + extraction du texte | ✅ PR #3 |
| Hadil | Premier jeu de 12 questions classées par niveau | ✅ PR #4 |
| Rihab | Tableau des 7 textes modifiant la loi 90-11 | ✅ PR #6 |
| Umm Kaltum | Script de test du LLM seul (Groq) | ✅ PR #7 |

### Constats
- La loi 90-11 contient 172 articles dans la version de WIPO Lex :
  158 articles d'origine + 73-1 à 73-6 + 8 articles « bis / ter / quater »
  ajoutés par des textes ultérieurs.
- Le tableau des versions (7 textes) concorde avec les 172 articles
  du texte WIPO (version 1997).
- La loi 22-16 (2022) ajoute les articles 56 bis à 56 bis 6, absents
  de la version WIPO : à intégrer.
- Le texte nettoyé contient encore des titres collés aux articles, des mots
  collés et un passage manquant (art. 7) : corrections prévues.
- Le modèle commun a été annoncé : `openai/gpt-oss-120b` (Groq).
  Clé Groq testée avec succès (code 200).
- Test du LLM seul (2 essais) : sans documents, le modèle répond en droit
  français si le pays n'est pas précisé, puis invente des textes et cite
  de mauvais articles en droit algérien (détails dans `llm_seul.md`).

### Difficultés
- Coupures de connexion avec GitHub (push/pull à refaire)
- 6 des 7 textes modificatifs datent d'avant 2002 : ce sont des scans,
  l'OCR est nécessaire
- Le jeu de questions est en anglais : à traduire en français

### Prévu semaine 2
- OCR des textes modificatifs scannés, en priorité l'ordonnance 96-21
  (JO n° 43 de 1996), qui modifie l'article 12 (CDD) au cœur de la
  question-test (Selssabil)
- Télécharger le JO n° 49 de 2022 et extraire la loi 22-16 (Nada)
- Corrections du texte 90-11 + ajout des articles 56 bis + version arabe (Ikram)
- Questions traduites en français + 5 questions en arabe (Hadil)
- Découpage en articles, embeddings, comparaison BM25 / sémantique


## Semaine 2

### Lundi 16/11
- Ikram : loi 90-11 corrigée (mots collés, art. 7) → 172 articles. Les 7 articles ajoutés par la loi 22-16 (56 bis à 56 bis 6) sont séparés dans loi_22_16.txt. PR fusionnée.
- Selssabil : OCR de l'ordonnance 96-21 (JO n° 43/1996) avec Tesseract + mesure sur une référence (art. 1er à 6).
  v1 (page entière) : CER 7,32 %, nombres 34/45. v2 (colonne par colonne) : CER 2,62 %, nombres 40/45. Voir docs/ocr.md.
- Rihab : début du découpage en articles sur le texte corrigé.

### Vendredi 20/11
- Vérification complète du dépôt (script) → liste des manques de la semaine.
- Découpage du texte arabe de la loi 90-11, puis nouvelle OCR arabe
  (colonnes de droite à gauche, 3 lectures fusionnées) : 155 articles sur 158.
  articles.json : 334 articles (179 FR + 155 AR).
- Jeu de test v3 : 20 questions avec articles de référence et réponse
  attendue (dont 5 en arabe et 4 hors corpus) + eval/questions.json.
- Script d'évaluation eval/run_eval.py (Recall@5, MRR, refus, par niveau
  et par langue).
- Remarque 1 : liste des textes modificatifs vérifiée (NATLEX, WIPO Lex) ;
  8e texte trouvé : loi de finances 2015 (art. 87 modifié, 87 bis abrogé).
- Corrections : art. 73-4 (numéro de page dans le texte), requirements.txt
  (groq, sentence-transformers, faiss-cpu, numpy).

## Semaine 3 — du 21/11 au 27/11/2026

### Organisation
- Liste des tâches restantes des semaines 1 à 3, répartie à parts égales entre les 6 membres, avec les dépendances entre tâches.
- Revue de chaque Pull Request avant fusion, avec un script de contrôle automatique (`revue_prs.py`, non versionné) : fichiers interdits, conformité à l'ontologie, structure des lots de relecture, retard sur `main`.
- Rappels à l'équipe : une branche par tâche créée depuis `main` à jour, une PR par sujet, pas de fusion de sa propre PR.

### Travail réalisé
| Membre | Tâche | État |
|---|---|---|
| Selssabil | Ontologie 1.1 (`docs/ontologie.md`, `data/graph/ontologie.json`) + test sur les données réelles (`src/graph/test_ontologie.py`) | ✅ PR #43 |
| Selssabil | Script de relecture du texte arabe (`src/parse/relecture_ar.py`) + découpage de l'ordonnance 96-21 en arabe (22 articles) | ✅ (semaine 2) |
| Selssabil | Relecture lot 1 (art. 1 à 26, saisie de l'art. 20) et lot 7 (ordonnance 96-21) | ✅ PR #53 |
| Selssabil | Fusion finale du texte arabe relu + corrections du français + rapport de relecture (`docs/relecture_ar.md`) | ✅ PR #72 |
| Selssabil | Revue et fusion des PR | ✅ |
| Nada | Relecture lot 3 (art. 54 à 79) | ✅ PR #44 |
| Nada | `relations.json` : 66 relations (35 modifie, 21 ajoute, 7 abroge, 3 applique) + `verifier_relations.py` + décrets d'application | ✅ PR #52 |
| Nada | Mesure manuelle du taux d'erreur de l'OCR arabe | ✅ PR #38 |
| Nada | Dates des JO, décret 96-98 (art. 156), écart arabe / français de l'art. 18 | ✅ PR #64, #67 |
| Ikram | `textes.json` : 13 textes (dont 3 décrets d'application) | ✅ PR #47 |
| Ikram | Constitution 2020 : articles 66 à 70 et 139, en français et en arabe | ✅ PR #48 |
| Ikram | Relecture lot 4 (art. 80 à 105, saisie de l'art. 100) | ✅ PR #49 |
| Ikram | Règles spécifiques de l'ontologie dans `verifier_graphe.py` (règles 2, 4 et 6) | ✅ PR #63, #65 |
| Rihab | Construction du graphe (`build_graph.py`), extraction des renvois et des notions (`extraire_entites.py`), export `data/graph/graphe.json` et `.graphml`, documentation (`docs/graphe.md`) | ✅ PR #60, #66, #73 |
| Rihab | Relecture lot 2 (art. 27 à 53) | ✅ PR #70 |
| Hadil | Relecture lot 5 (art. 106 à 131) | ✅ PR #59 |
| Hadil | Filtre des textes du droit du travail + évaluation | ✅ PR #58 |
| Hadil | Requêtes Q1 à Q3 sur le graphe | ✅ PR #61, #62 |
| Hadil | Calibration du seuil BM25 | PR #68, #69 ✅ |
| Oum Keltoum | Échantillon annoté pour le filtre (20 textes) | ✅ PR #45 |
| Oum Keltoum | Calibration du seuil sémantique + relecture lot 6 (art. 132 à 158) | ✅ PR #55 |
| Oum Keltoum | Recalcul des embeddings (337 articles) et de la calibration après la fusion | ✅ PR #74, #NUMERO |

### Résultats
- **Ontologie 1.1** : 4 classes (Texte, Article, Version, Notion), 8 relations, 24 notions, 9 questions de compétence. Testée sur `articles.json` (334 articles, aucun identifiant en double).
- **Graphe** : 623 nœuds (13 textes, 211 articles, 375 versions, 24 notions) et 834 relations, 0 avertissement à la construction ; `verifier_graphe.py` et `verifier_relations.py` : OK. Reconstruit après la fusion du texte arabe relu ; résultat identique sur deux machines.
- **Requêtes** (sur `graphe.json`) :
  - Q1 : l'ordonnance 97-03 a abrogé les articles 22 à 26 ;
  - Q2 : l'article 12 a été modifié par l'ordonnance 96-21 (art. 2), le 9 juillet 1996, JO n° 43/1996 ;
  - Q3 : articles en vigueur du chapitre « Durée du travail » : 27 à 32.
- **Seuils de refus** (choisis sur `eval/calibration.json`, C01 à C10, puis testés sur `eval/questions.json`) :
  - sémantique : 0,604 sépare parfaitement la calibration, mais refuse 5 questions réelles sur 16 → 0,53 conservé ;
  - BM25 (français) : 20,09 → 4 / 4 questions hors corpus refusées, 3 / 16 refus à tort ; le seuil arabe reste provisoire (aucune question arabe hors corpus).
- **Après la fusion** : embeddings et évaluation recalculés sur le corpus final (337 articles) ; recherche sémantique inchangée (Hit@5 94 %, MRR 0,86, seuil 0,53) ; BM25 : MRR 0,47 → 0,50 grâce au texte arabe relu.
- **Filtre** (titre seul) : 20 / 20 sur l'échantillon qui a servi à écrire les règles ; sur 20 nouveaux titres du JO n° 77/2026 : précision 100 %, rappel 50 %, exactitude 95 %.
- **Relecture arabe** : loi 90-11 relue en entier (158 / 158, dont 20, 69 et 100 saisis à la main) et ordonnance 96-21 (22 / 22). CER de l'OCR arabe : 23,0 % (90-11) et 7,5 % (96-21) ; nombres faux ou perdus par l'OCR : 13,2 % et 17,4 % (`docs/relecture_ar.md`).

### Constats
- La loi de finances pour 2015 (loi n° 14-10, JO n° 78/2014) est un 8e texte modificatif : art. 89 (modifie l'art. 87) et art. 90 (abroge l'art. 87 bis).
- Art. 18 (période d'essai) : l'édition arabe originale du JO n° 17/1990 dit « six (6) mois », la traduction française du même JO dit « dix (10) mois » : écart constaté entre les deux éditions, présent dès 1990, aucun texte modificatif ; l'édition arabe fait foi (`docs/versions.md`).
- Un 4e décret d'application est identifié (décret exécutif 96-98, art. 156), pas encore intégré au graphe.
- Les articles insérés (12 bis, 56 bis…) sont rattachés au texte qu'ils complètent (`loi:90-11/art:56 bis`), le texte modificatif porte la relation « ajoute ».
- Le seuil qui sépare parfaitement la calibration ne se généralise pas aux questions de test : la séparation entre questions réelles et hors corpus proches du droit du travail reste difficile.

### Difficultés
- Deux PR modifiant le même fichier (`docs/recherche.md`) : conflit résolu en regroupant les deux versions avant la fusion.

### Prévu semaine 4
- Suivi des versions : au moins trois articles réellement modifiés (par ex. art. 12, 87, 22) avec toutes leurs versions et leur date de début de validité, pour répondre à « que disait l'article en [année] ? » ; un article abrogé n'est jamais présenté comme actuel.
- Réponse par le modèle commun (`openai/gpt-oss-120b`) à partir des articles retrouvés, au format imposé : réponse courte, explication simple, articles cités avec leur version, niveau de confiance et limites ; refus « je ne trouve pas de règle dans le corpus » hors périmètre ; cache des appels.
- Jeu de test porté à 30 questions (réponse attendue + article de référence).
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
| Oum Keltoum | Recalcul des embeddings (337 articles) et de la calibration après la fusion | ✅ PR #74 |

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

## Semaine 4 — du 28/11 au 04/12/2026

Brique visée : **Raisonnement (difficulté 7)** — règles explicites + raisonnement du LLM, chaînes multi-étapes sur le graphe.

### Organisation
- Tâches réparties entre les 6 membres avec une chaîne de dépendances : `versions.json` (Nada) → règles (Ikram) → chaînes (Hadil) → réponse LLM (Oum Keltoum) → intégration et tests (Selssabil) ; graphe (Rihab) en parallèle.
- Chaque PR qui touche les données ou le code est testée **fusionnée avec `main`** (branche temporaire) avant d'être acceptée, pour vérifier que les tests des autres membres passent encore.
- Corrections demandées par l'enseignant : « erreur de traduction » remplacé par « écart constaté » (journal, `corriger_fr.py`).

### Travail réalisé
| Membre | Tâche | État |
|---|---|---|
| Selssabil | Comparaison AR/FR lot 1 (art. 1 à 26) : écart de l'art. 18 ; tableau final `docs/ecarts_ar_fr.md` (6 lots) | ✅ |
| Selssabil | Questions Q21 (datée, art. 12) et Q22 (arabe, art. 12 et 14) ; fusion des 32 questions (`eval/fusionner_questions.py`) | ✅ PR #107 |
| Selssabil | Revue et tests de toutes les PR ; graphe reconstruit avec les dates finales ; corrections de l'enseignant | ✅ |
| Nada | `data/processed/versions.json` : 12 versions (art. 12, 22, 87, 87 bis) | ✅ PR #86 |
| Nada | Dates d'entrée en vigueur (publication au JO) + `date_texte` (signature), règle dans `docs/versions.md` | ✅ PR #98 |
| Nada | Lot 3 (art. 54 à 79), questions Q23 (datée) et Q24 (arabe) | ✅ PR #87 |
| Ikram | Règles explicites `src/reasoning/regles.py` (`version_en_vigueur`, `est_abroge`, `texte_prevaut`, `anciennete`) + tests | ✅ PR #82, #94, #101 |
| Ikram | Report d'effet de l'ord. 97-03 (art. 9) : fin de l'art. 22 au 12/03/1997 ; limite d'`est_abroge` documentée | ✅ PR #102 |
| Ikram | Justesse du graphe (20 relations), lot 4 (écarts art. 99 et 101), questions Q27/Q28 | ✅ PR #78, #81, #84, #89 |
| Hadil | Chaînes multi-étapes `src/reasoning/chaines.py` (Q4 à Q9 + Karim) + 10 tests | ✅ PR #97 |
| Hadil | Lot 5 (art. 106 à 131), questions Q29/Q30, mise à jour du filtre | ✅ PR #97 |
| Oum Keltoum | Réponse LLM `src/rag/repondre.py` (format a/b/c/d, cache, 1 appel) + `docs/reponse_karim.md` | ✅ PR #104 |
| Oum Keltoum | Lot 6 (écarts art. 150 et 157), questions Q31/Q32, comparaison des seuils sur C01–C10 | ✅ PR #79, #80 |
| Rihab | Versions temporelles de `versions.json` intégrées au graphe (`build_graph.py`, `verifier_graphe.py`, `docs/graphe.md`) | ✅ PR #103 |
| Rihab | Décret 96-98 (art. 156) intégré au graphe ; lot 2 (art. 27 à 53) ; questions Q25/Q26 | ✅ PR #90, #95, #106 |

### Résultats
- **Versions datées** : 12 versions pour 4 articles. `date_debut`/`date_fin` = date d'entrée en vigueur (publication au JO, sauf disposition contraire : LF 2015 → 01/01/2015 ; ord. 97-03, art. 9 → 12/03/1997) ; `date_texte` = date de signature. Dans le graphe, la date des relations reste la date du texte.
- **Règles explicites** : `version_en_vigueur(article, date)` choisit la version telle que `date_debut ≤ date < date_fin`. Art. 12 : version de 1990 en mars 1995, version de l'ord. 96-21 au 01/08/1996 et en 1998 ; art. 22 : version de 1990 au 01/02/1997 (abrogation pas encore en vigueur).
- **Chaînes multi-étapes** : Q4 à Q9 répondues à partir des relations du graphe ; une relation absente est signalée comme lacune du graphe, sans conclure que la règle n'existe pas. Cas Karim en 8 étapes : faits, versions de l'art. 12 à l'embauche (1995) et à la rupture (1998), art. 14, ancienneté, délai-congé (art. 73-5), limites.
- **Réponse au cas Karim** (`openai/gpt-oss-120b`, 1 appel, cache) : format a/b/c/d ; cite l'art. 12 dans sa version 25/04/1990 → 10/07/1996 et la modification par l'ord. 96-21 ; présente l'art. 14 comme disposition candidate sans conclure automatiquement à la requalification ; ne chiffre pas le délai-congé, renvoyé aux conventions collectives absentes du corpus.
- **Tests** : 27 tests (`tests.test_regles`, `tests.test_chaines`) passent ; ontologie : « Tout est correct ».
- **Graphe** : 636 nœuds (14 textes, 211 articles, 387 versions, 24 notions) et 847 relations ; 12 versions temporelles ajoutées sans supprimer les éditions existantes.
- **Écarts arabe / français** (loi 90-11, JO n° 17/1990) : 54 articles contenant des nombres vérifiés sur l'image des deux PDF, **5 écarts constatés** :
  - art. 18 : période d'essai 6 mois (AR) / 10 mois (FR) ;
  - art. 99 : « de 161 à 400 travailleurs » (AR) / « de 151 à 400 » (FR) ; la tranche précédente s'arrête à 150 dans les deux éditions ;
  - art. 101 : « ثلاث (30) سنوات » (AR, mot et chiffre contradictoires) / « trois (3) ans » (FR) ;
  - art. 150 : emprisonnement « de trois mois » (AR) / « d'un (1) mois à trois (3) mois » (FR) ;
  - art. 157 : ordonnance 71-74 « du 16 novembre 1971 » (AR) / « du 8 novembre 1971 » (FR), alors que les visas en français citent le 16 novembre.
- **Jeu d'évaluation** : 32 questions dans `eval/questions.json` (Q21 à Q32 ajoutées : questions datées, multi-étapes, en arabe, comparaison AR/FR).

### Constats
- La date de publication n'est pas toujours la date d'entrée en vigueur : l'ord. 97-03 (JO du 12/01/1997) ne s'applique que deux mois plus tard (art. 9). Il faut lire la disposition finale de chaque texte modificatif.
- Une partie des écarts AR/FR ne vient pas de la traduction : l'art. 101 est une contradiction interne à l'édition arabe, l'art. 157 une incohérence interne à l'édition française.
- Donner au LLM une chaîne de preuves structurée (articles, versions, dates, limites) permet de vérifier chaque élément de sa réponse ; la comparaison avec des passages bruts n'a pas encore été mesurée.

### Difficultés
- Un changement de données (`versions.json`) a cassé deux tests d'un autre membre qui contenaient l'ancienne date en dur : corrigé, et chaque PR de données est désormais testée avec tout `main`.
- Le graphe a été construit sur une branche en retard de 29 commits (anciennes dates) : reconstruit après la fusion.
- Coupures de connexion avec GitHub pendant les revues.

### Limites
- `repondre.py` ne traite pour l'instant que le cas Karim (prompt spécifique).
- `est_abroge` lit la date du graphe (signature) et non la date d'entrée en vigueur.
- L'indicateur `divergence_ar_fr` n'est pas encore dans le graphe : les écarts sont signalés au moment de la réponse (`repondre.py` lit `docs/ecarts_ar_fr.md`).
- Seuls les nombres ont été comparés entre les éditions AR et FR ; seuls 4 articles ont des versions datées.

### Prévu semaine 5
- Généraliser `repondre.py` aux 32 questions et lancer l'évaluation complète (justesse, citation de la bonne version, refus hors corpus).
- Corriger `est_abroge` avec les dates d'entrée en vigueur.
- Ajouter l'indicateur `divergence_ar_fr` au graphe (art. 18, 99, 101, 150, 157).
- Étendre `versions.json` aux autres articles modifiés (ord. 96-21, ord. 97-03, loi 91-29…).

## Semaine 5 — du 05/12 au 11/12/2026

Brique visée : **Évaluation du raisonnement, question libre et interface** — mesurer ce que donnent les chaînes et les réponses (système contre LLM seul), répondre à une question quelconque avec vérification des citations, et rendre le système utilisable dans une interface web.

### Organisation
- Prise en compte des remarques de l'enseignant sur la semaine 4 : justesse du graphe mesurée sur 20 relations, `versions.md` complété, évaluation du raisonnement en k sur n comparée au LLM seul.
- Réponse de l'enseignant à notre question : la convention des dates (entrée en vigueur à la publication au JO, sauf disposition contraire) est validée et écrite dans `docs/versions.md` ; l'évaluation porte d'abord sur Karim et les questions datées, puis sera étendue aux 32 questions.
- Nouvelle échéance annoncée par l'enseignant : le code doit être terminé pour le week-end du 12–13/12, le rapport final suit. Les tâches restantes ont été réparties pour avancer en parallèle.
- Chaque PR est testée fusionnée avec `main` sur une branche temporaire avant d'être acceptée ; une PR basée sur un `main` ancien est mise à jour avant la revue.

### Travail réalisé

| Membre | Tâche | État |
|---|---|---|
| Selssabil | Grille d'évaluation du raisonnement : 10 questions, éléments obligatoires, erreurs graves, double correction, LLM seul sur 9 questions (`docs/grille_evaluation.md`) | ✅ PR #114 |
| Selssabil | Trace de la réponse Karim, régénérée après #122 (`docs/trace_karim.md`) | ✅ PR #115, #123 |
| Selssabil | Évaluation de la recherche relancée sur les 32 questions | ✅ PR #126 |
| Selssabil | Interface web FastAPI + HTML/JS, 6 pages (`app/api.py`, `app/static/`) | ⏳ PR #124 (testée par Ikram) |
| Selssabil | Revue et tests de toutes les PR | ✅ |
| Ikram | `est_abroge` utilise la date d'entrée en vigueur de l'abrogation | ✅ PR #110 |
| Ikram | Audit de justesse du graphe sur 20 relations | ✅ PR #111 |
| Ikram | Comparaison LLM seul / système sur Karim, limites historiques des art. 14 et 73 | ✅ PR #112, #113 |
| Ikram | `repondre(question_id)` généralisé aux 10 questions, un seul prompt, cache par question | ✅ PR #120 |
| Ikram | Énoncé complet de Karim, réponses entièrement en arabe, relecture « non indiqué », prompt v2 | ✅ PR #122 |
| Ikram | Règles générales du prompt v3 et suppression d'une fuite de la réponse attendue pour Q25 | ✅ PR #127 |
| Ikram | Test complet des 6 pages de l'interface (bug trouvé sur CQ4/CQ5, corrigé) | ✅ review #124 |
| Nada | `versions.json` complété avec l'article 13 | ✅ PR #109 |
| Nada | Question libre `repondre_question` (recherche → version à la date → retrait des abrogés → ancienneté en code → hiérarchie des textes → écarts AR/FR → LLM en JSON avec cache) et vérificateur des citations (`src/rag/verifier.py`) + 5 tests | ✅ PR #130 |
| Rihab | Écarts AR/FR dans le graphe (`divergence_ar_fr`), ontologie 1.2, correction de l'export GraphML | ✅ PR #117 |
| Rihab | Corrections de #118 → #136 (fermée, doublon), puis règle du LLM seul dans la grille | ✅ PR #140 |
| Hadil | Script d'évaluation système contre LLM seul sur les 10 questions (`eval/eval_raisonnement.py`) ; chaînes : art. 14 et 73-x marqués « candidats non vérifiés temporellement » | ⏳ PR #141 (remplace #118 et #129) |
| Oum Keltoum | README complet, `docs/appels_llm.md`, collecte rejouée sur les JO n° 82 et 83/2026 sans doublon | ✅ PR #125 |
| Oum Keltoum | README entièrement en français, instructions d'installation et de lancement de l'interface | ✅ PR #128 |
| Oum Keltoum | Vérification de l'installation dans un environnement Python séparé : tests, `src/graph/test_ontologie.py` (« Tout est correct »), démarrage de l'interface (réponses HTTP 200) | ✅ |

### Résultats

- **Recherche sur les 32 questions** (28 dans le corpus, 4 hors corpus) :

| Méthode | Hit@5 | MRR | Recall@5 | Hors corpus refusées | Refus à tort |
|---|---:|---:|---:|---:|---:|
| BM25 | 82 % | 0,66 | 77 % | 100 % | 14 % |
| Sémantique (bge-m3) | 96 % | 0,85 | 89 % | 50 % | 0 % |

Les résultats de la recherche sémantique restent stables par rapport au jeu de 20 questions (Hit@5 94 %, MRR 0,86).

- **Questions d'évaluation** : `repondre(question_id)` traite les 10 questions de la grille avec un seul prompt (v3), au format a/b/c/d, 1 appel LLM par question au premier passage puis 0 grâce au cache ; réponses entièrement en arabe pour les questions arabes.
- **Question libre** : testée sur « Un contrat de travail peut-il être conclu à l'oral ? » (art. 8, 9 et 10), sur « Quel est le jour de repos hebdomadaire légal ? » (vendredi, art. 33), sur une question hors corpus (« préavis en France » : refus « je ne trouve pas de règle dans le corpus », 0 appel LLM) et sur une question en arabe (période d'essai : 6 mois selon l'édition arabe de l'art. 18, écart avec la traduction française signalé).
- **Exemples, même modèle et même question, avant la correction à la grille** :
  - Q25 (durée du travail en 1996) : le système retrouve l'art. 22 dans sa version du 25/04/1990 au 12/03/1997, soit 44 heures ; le LLM seul répond 40 heures (valeur postérieure à l'ord. 97-03).
  - Q21 (cas de CDD en mars 1995) : le système donne les 4 cas de l'art. 12 dans sa version de 1990 ; le LLM seul cite une « ordonnance n° 90-08 » et liste 7 cas, dont l'intérim et l'apprentissage.
  - Q28 (art. 87 bis en juin 2016) : le système cite la loi de finances 2015, art. 90, avec effet au 01/01/2015 ; le LLM seul invente une « loi n° 15-06 du 30 juin 2015 ».
- **Graphe** : 640 nœuds, 851 relations ; ontologie 1.2 ; justesse vérifiée sur 20 relations.
- **Interface web** (6 pages) : assistant (questions d'évaluation et question libre, réponse a/b/c/d, trace, articles cités dans leur version datée, texte historique distingué du texte applicable), versions historiques (frise et différences), code du travail (texte FR et AR côte à côte, recherche, filtres, relations du graphe), comparaison AR/FR (5 écarts), graphe interactif, qualité du système (résultats lus depuis `eval/resultats/`).
- **Tests** : 43 tests passent.

### Constats

- La date du texte n'est pas la date d'effet : l'abrogation de l'art. 87 bis est datée du 30/12/2014 mais prend effet le 01/01/2015. `est_abroge` et l'interface utilisent maintenant la date d'effet.
- Sans document, le LLM seul invente des textes (lois, décrets, articles de la Constitution) avec des numéros et des dates précis, sans exprimer d'incertitude.
- La recherche sémantique retrouve mieux les articles, mais BM25 refuse mieux les questions hors corpus : aucune des deux méthodes ne suffit seule pour le refus.
- Une règle ajoutée dans le prompt pour une seule question (Q25) contenait la réponse attendue : repérée en revue et retirée, car elle aurait faussé l'évaluation. Seules des règles générales sont gardées.
- Pour les articles sans version datée (art. 14, 73-2 à 73-6), la chaîne les présente maintenant comme candidats non vérifiés temporellement au lieu de preuves.

### Difficultés

- Une PR contenait le fichier `.env` avec une clé API : la clé a été révoquée, la PR fermée (#118, puis #141). Règle rappelée : ne jamais utiliser « Add files via upload » sur GitHub.
- Plusieurs branches parties d'un `main` ancien : fonctions introuvables, trace régénérée avec un ancien cache. Solution : fusionner `origin/main` dans sa branche avant la PR.
- Encodage sous Windows (cp1252) lors de l'affichage des réponses en arabe : résolu avec `PYTHONIOENCODING=utf-8`.
- Conflits sur le README entre deux PR qui modifiaient la même section : résolus à la fusion.

### Limites

- La question libre utilise seulement la recherche sémantique pour le refus (2 questions hors corpus sur 4 acceptées sur le jeu de 32).
- Le vérificateur contrôle la liste des citations, pas encore les numéros d'articles écrits dans le texte de la réponse.
- Pour les questions datées de l'évaluation, l'article et la date des faits viennent de l'annotation de la question, pas d'une recherche automatique.
- Seuls quelques articles ont des versions datées ; les autres éditions n'ont pas d'intervalle de validité.
- La correction à la grille porte sur n = 10 : le résultat est indicatif et la correction n'est pas faite à l'aveugle.

### Prévu semaine 6

- Correction des 10 réponses à la grille par deux correctrices indépendantes (Selssabil, Nada) et résultat k/n du système et du LLM seul.
- Suivi de la question libre : le vérificateur contrôle aussi le texte de la réponse et compte les citations rejetées ; JSON invalide du LLM géré (Nada).
- Refus combinant BM25 et sémantique ; date d'effet ajoutée à la chaîne de CQ7 (Ikram).
- Évaluation en un clic sur les 32 questions, avec la question libre (Hadil) ; LLM seul sur les 32 questions (Rihab).
- Fusion de l'interface (#124).
- Test d'installation de zéro sur la version finale (Oum Keltoum).
- Rapport final.


## Complément — préparation de l'évaluation finale (11/12/2026)

### Travail documentaire préparé
- Hadil : création de `docs/utilisation_ia.md`, avec sa déclaration d'utilisation des outils IA et un modèle à compléter individuellement par les autres membres.
- Hadil : rédaction du protocole comparatif des 32 questions dans `docs/protocole_evaluation_32.md` et préparation du contenu des diapositives dans `docs/slides_protocole_32.md`.
- Le protocole distingue explicitement les métriques de recherche déjà disponibles des scores de justesse des réponses finales.
- Les résultats comparatifs Jurideazor / LLM seul restent à compléter après vérification des sorties réelles et de la correction des réponses.

### Sécurité des clés
- L'historique du projet mentionne déjà une clé Groq exposée dans une ancienne PR (#118), ensuite révoquée.
- Le contrôle exhaustif de toutes les références Git avec `git log --all` reste à exécuter et à consigner ; aucune conclusion d'audit complet n'est annoncée dans cette mise à jour.


### Complément — résultat du scan Git (11/12/2026)
- Vérification effectuée localement après récupération des références distantes (`git fetch --all --prune`), avec recherche des changements contenant le motif `gsk_`.
- Un commit correspondant a été identifié : `d92997760d44c242cdd5b6ca625a66b11a4bc344` (`Create .env`, 08/12/2026), fichier `.env`.
- Inspection limitée aux noms des variables : le fichier contenait `GROQ_API_KEY`. La valeur de la clé n'a pas été affichée ni recopiée.
- **Action de sécurité requise :** vérifier dans la console Groq que la clé concernée est révoquée, puis vérifier que les secrets GitHub/Codespaces utilisent une nouvelle clé. L'audit ne doit être marqué « traité » qu'après confirmation de cette rotation.
- Le scan avec `git log --all -G 'gsk_' --format="COMMIT %H %s" --name-only` a retourné ce commit dans le clone local et les références récupérées. Ce résultat couvre les références disponibles localement, pas d'éventuelles copies externes ou forks.
- Aucun contenu de clé n'est consigné dans le journal.


### Complément — résultats de l'évaluation des 32 questions (11/12/2026)

- Analyse du fichier `eval/resultats_32.json`, exécuté le 11/12/2026 à 20:39:21 UTC avec `openai/gpt-oss-120b`, température 0 ; aucun quota atteint.
- Couverture technique : Jurideazor 32/32 et LLM seul 32/32.
- Jurideazor : 35/44 citations de référence correctes ; rappel 79,55 %, précision 62,5 % ; 3/4 refus corrects hors corpus ; 0/28 refus à tort.
- Vérification temporelle automatique : 4/5 questions datées marquées correctes ; Q31 reste à vérifier (articles 22 et 31 manquants dans la couverture temporelle).
- Appels LLM : 5 pour chaque système ; cache hits : 24 pour Jurideazor et 27 pour le LLM seul.
- **Limite d'interprétation :** les statuts techniques `ok` ne signifient pas que les réponses sont juridiquement correctes. Le JSON ne fournit pas de correction humaine globale des 32 réponses ; aucun taux global de justesse des réponses n'est donc annoncé.
- Les résultats détaillés et les précautions de publication sont consignés dans `docs/protocole_evaluation_32.md` et `docs/slides_protocole_32.md`.


### Complément — analyse ciblée de Q31 (11/12/2026)
- La question Q31 porte sur la limite hebdomadaire des heures supplémentaires au 01/06/1995 et attend les articles 22 et 31.
- La version de 1990 de l'article 22 est présente dans `versions.json` du 25/04/1990 au 12/03/1997 ; elle fixe la durée légale à 44 heures par semaine. Elle couvre donc la date des faits.
- Jurideazor répond que les heures supplémentaires ne peuvent dépasser 20 % de la durée légale hebdomadaire et cite l'article 31, mais sa réponse ne cite pas l'article 22. Le calcul indicatif est 20 % × 44 = 8,8 heures par semaine.
- **Réserve :** l'article 31 a été modifié par l'ordonnance 96-21 et sa version applicable en 1995 n'est pas suivie dans `versions.json`. Il faut comparer le texte original du JO n° 17/1990 et le texte modificatif du JO n° 43/1996 avant de valider juridiquement le résultat. Q31 reste donc à vérifier dans le contrôle temporel.
- Le LLM seul annonce 10 heures supplémentaires et un plafond global de 48 heures ; ces affirmations restent à vérifier sur les textes officiels et ne sont pas considérées comme validées par le JSON.


### Vérification documentaire officielle de Q31 (11/12/2026)
- Source officielle : JO n° 17 du 25/04/1990, p. 491, article 31 : plafond général des heures supplémentaires fixé à 20 % de la durée légale.
- Source officielle : ordonnance n° 96-21 du 09/07/1996, JO n° 43 du 10/07/1996, article 5 : ajout de dérogations exceptionnelles à l'article 31, sans remplacement du plafond général.
- Pour la question datée du 01/06/1995, l'article 22 applicable fixe la durée légale à 44 h/semaine ; le plafond est donc 8,8 h/semaine (20 % × 44). La réponse Jurideazor indique le taux mais omet de citer l'article 22. La réponse LLM seul (10 h et 48 h total) n'est pas étayée par les références vérifiées.
- Le contrôle automatique reste à 4/5 car l'article 31 n'est pas encore intégré au suivi historique de `versions.json`. La vérification juridique manuelle de Q31 est faite ; l'enrichissement de la base temporelle reste un travail technique distinct.

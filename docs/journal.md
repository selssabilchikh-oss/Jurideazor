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

## Semaines 5 et 6 — du 05/12/2026 au 12/12/2026

Brique visée : **Généralisation du RAG, évaluation et finalisation du projet** — réponses aux questions de compétence, amélioration des données juridiques, intégration de l'interface et préparation de l'installation.

*Bilan rédigé à partir des travaux et vérifications disponibles jusqu'au 10/12/2026. Les éventuelles activités des 11 et 12 décembre restent à compléter.*

### Organisation
- Poursuite du travail en branches dédiées et par Pull Requests, avec intégration progressive des développements dans `main`.
- Travail réparti entre les six membres : interface et intégration, RAG générique, suivi des versions, raisonnement et évaluation, graphe juridique, documentation et installation.
- Vérification des fonctionnalités et des tests après les intégrations afin de limiter les régressions.

### Travail réalisé

| Membre | Tâche | État |
|---|---|---|
| Selssabil | Développement de l'interface web FastAPI : assistant, consultation des versions historiques, page du Code du travail, graphe juridique interactif et page de qualité | ✅ Commits de la période |
| Selssabil | Corrections de l'interface à la suite de la revue d'Ikram et intégration des améliorations | ✅ |
| Selssabil | Relance de l'évaluation de la recherche sur 32 questions avec BM25 et BGE-M3 ; mise à jour de `docs/recherche_resultats.md` | ✅ |
| Selssabil | Mise à jour de la grille d'évaluation du raisonnement pour CQ4 à CQ9 et de la trace du cas Karim | ✅ |
| Ikram | Généralisation de `src/rag/repondre.py` à plusieurs questions d'évaluation, avec une interface commune `repondre(question_id)` | ✅ |
| Ikram | Tests du RAG générique sur les questions prises en charge, amélioration des prompts multilingues et correction de la fuite de réponse dans le prompt de Q25 | ✅ |
| Ikram | Prise en compte des dates effectives d'abrogation dans le raisonnement et audit de cohérence du graphe | ✅ |
| Nada | Ajout des versions françaises et arabes de l'article 13 dans `data/processed/versions.json` | ✅ |
| Nada | Mise à jour de `docs/versions.md` : convention des dates et liens vers les sources officielles ; vérification des entrées de versions | ✅ |
| Hadil | Évaluation du raisonnement et des refus hors corpus (`eval/eval_raisonnement.py`), rapports de résultats et évaluation des questions C01 à C10 | ✅ |
| Hadil | Correction des identifiants des questions et comparaison avec le LLM seul | ✅ |
| Rihab | Ajout des divergences arabe/français au graphe juridique | ✅ |
| Rihab | Correction de l'export GraphML, amélioration du constructeur du graphe, tests et documentation associés | ✅ |
| Oum Keltoum | Finalisation du README en français : présentation du projet, prérequis, installation, configuration, commandes d'utilisation, tests, interface et limites | ✅ Commit `1944b70` |
| Oum Keltoum | Vérification des instructions d'installation et des dépendances dans `requirements.txt` | ✅ |
| Oum Keltoum | Vérification des tests automatisés, du script de validation de l'ontologie et du démarrage de l'interface FastAPI dans un environnement Python séparé | ✅ |

### Résultats

- **RAG générique** : l'interface `repondre(question_id) -> texte` permet d'appeler une réponse à partir d'un identifiant de question, sans conserver uniquement le traitement spécifique du cas Karim. Les questions de compétence prises en charge comprennent CQ4 à CQ9, en plus des questions d'évaluation intégrées. Les tests couvrent notamment les dix questions prévues par le module générique ; cela ne signifie pas que les 32 questions du jeu de recherche sont toutes traitées par le RAG.
- **Évaluation de la recherche** : le jeu `eval/questions.json` contient 32 questions. La recherche BM25 et la recherche sémantique BGE-M3 ont été réévaluées et les résultats documentés dans `docs/recherche_resultats.md`. Cette évaluation mesure la récupération des articles pertinents ; elle ne doit pas être confondue avec l'évaluation de la qualité des réponses générées par le LLM.
- **Évaluation du raisonnement** : les grilles et rapports ont été complétés pour les questions de compétence et les refus hors corpus. La comparaison avec le LLM seul permet de distinguer les réponses produites avec les éléments juridiques du projet des réponses générées sans cette chaîne de preuves.
- **Suivi des versions** : les versions de l'article 13 ont été ajoutées en français et en arabe. Le suivi des versions documenté dans `docs/versions.md` comporte désormais 16 entrées vérifiées sur 16, selon le bilan de vérification de cette documentation.
- **Graphe juridique** : les divergences entre les éditions arabe et française ont été ajoutées au modèle du graphe. L'export GraphML et les tests associés ont également été corrigés.
- **README et installation** : le README a été finalisé en français. Il documente les prérequis, la création de l'environnement virtuel, l'installation des dépendances, la configuration, les commandes de test et le lancement de l'interface.
- **Tests automatisés** : dans l'environnement Python de vérification, `python -m unittest discover -s tests -v` exécute 38 tests avec le résultat `OK`. La commande `python -m pytest tests -q` donne également 38 tests réussis et 14 sous-tests réussis.
- **Validation de l'ontologie** : l'exécution directe de `python src/graph/test_ontologie.py` se termine par `Tout est correct`.
- **Interface web** : l'application FastAPI démarre avec Uvicorn. Les requêtes testées vers `/`, les fichiers statiques et plusieurs endpoints de l'API ont répondu avec les statuts HTTP 200 ou 304 attendus.
- **Environnement de vérification** : les dépendances FastAPI, Uvicorn, pytest et Streamlit ont été retrouvées dans l'environnement Python séparé utilisé pour les vérifications.

### Constats
- La généralisation du RAG nécessite de distinguer les identifiants des questions d'évaluation des identifiants des questions de compétence de l'ontologie. Une convention commune évite les erreurs d'appel entre les modules.
- Les questions de compétence du graphe et les questions du jeu de recherche ne mesurent pas la même chose : les premières vérifient le raisonnement sur les relations juridiques, tandis que les secondes évaluent notamment la capacité à retrouver les articles pertinents.
- Les dates d'entrée en vigueur doivent être distinguées des dates de signature et de publication pour éviter de présenter une version ou une abrogation à une date incorrecte.
- La documentation d'installation doit correspondre aux dépendances réellement utilisées et aux commandes effectivement vérifiées.
- Le lancement réussi de l'interface et les réponses HTTP obtenues valident le démarrage et les endpoints testés, mais ne constituent pas à eux seuls une validation exhaustive de toutes les fonctionnalités de l'interface.

### Difficultés
- La généralisation du RAG a nécessité de corriger les identifiants utilisés pour appeler les différentes questions et de maintenir une interface commune entre les modules.
- Une fuite de réponse dans le prompt de Q25 a dû être corrigée afin que le modèle ne reçoive pas directement la réponse attendue.
- Les vérifications de tests ont nécessité de distinguer les vrais modules de tests pytest du script autonome de validation de l'ontologie (`src/graph/test_ontologie.py`), qui doit être lancé directement.
- Les vérifications de l'installation ont été réalisées dans un environnement Python séparé afin de contrôler la disponibilité des dépendances sans se limiter à l'environnement de développement habituel.

### Limites
- Le RAG générique couvre les questions intégrées et prises en charge par le module ; il ne faut pas assimiler cette couverture à une génération de réponses validée pour les 32 questions du jeu de recherche.
- Les résultats de recherche, les résultats du raisonnement et les résultats du LLM seul correspondent à des évaluations différentes et doivent rester présentés séparément.
- Le démarrage de FastAPI et les réponses positives des endpoints testés ne remplacent pas une recette fonctionnelle complète de toutes les pages et interactions.
- Le bilan de cette section s'arrête aux vérifications disponibles au 10/12/2026 ; les travaux éventuels des 11 et 12 décembre devront être ajoutés avant la clôture définitive de la période.

### Prévu pour la suite
- Compléter le journal avec les éventuels travaux réalisés les 11 et 12 décembre.
- Vérifier l'intégration finale des branches et la cohérence de `main`.
- Effectuer une dernière vérification de la documentation, des dépendances et des commandes d'installation.
- Consolider les résultats des évaluations de recherche, de raisonnement et de génération de réponses dans les rapports du projet.
- Préparer la démonstration finale en distinguant clairement les fonctionnalités testées, les résultats mesurés et les limites restantes.
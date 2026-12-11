# Protocole d'évaluation comparative sur 32 questions

## 1. Objectif

Évaluer le comportement de Jurideazor sur le jeu complet de 32 questions et le comparer à une baseline utilisant le même modèle de langage sans documents juridiques. L'évaluation doit mesurer la capacité du système à retrouver les bonnes dispositions, respecter leur version temporelle, produire des réponses fondées et refuser les questions hors du périmètre du corpus.

Ce protocole distingue l'évaluation de la recherche documentaire de l'évaluation de la réponse générée. Les résultats de recherche déjà disponibles ne doivent pas être présentés comme des scores de justesse des réponses finales.

## 2. Jeu de questions

Le jeu contient 32 questions identifiées de Q01 à Q32 :
- 28 questions dont les références attendues se trouvent dans le corpus ;
- 4 questions hors corpus, utilisées notamment pour mesurer le comportement de refus ;
- des questions en français et en arabe ;
- plusieurs niveaux de difficulté et des questions datées lorsque la version historique d'un article est importante.

Les références attendues sont annotées dans `eval/questions.json`. Le script vérifie que le fichier contient exactement 32 questions et que leurs identifiants ne sont pas dupliqués.

## 3. Systèmes comparés

### A. Jurideazor

Le système complet reçoit la question, sa langue et, lorsqu'elle est renseignée, la date des faits. Il exécute le pipeline de question libre :
1. recherche des articles pertinents ;
2. sélection de la version applicable à la date de référence ;
3. prise en compte des articles abrogés ;
4. génération de la réponse avec le modèle configuré ;
5. vérification des citations et conservation des informations de trace.

Les réponses déjà présentes dans le cache peuvent être réutilisées. Le nombre d'appels LLM réellement effectués est enregistré par question.

### B. LLM seul (baseline)

Le LLM seul reçoit le même texte de question, précédé de « En droit du travail algérien : », sans article ni autre document juridique fourni par le système. Il utilise le même modèle que Jurideazor et une température de 0.

Cette baseline permet de comparer le modèle lorsqu'il répond à partir de ses connaissances internes avec le système qui s'appuie sur le corpus, les versions et les vérifications.

## 4. Exécution reproductible

Depuis la racine du dépôt :

```bash
python eval/run_all.py
```

Pour forcer une nouvelle génération au lieu de réutiliser les caches :

```bash
python eval/run_all.py --force
```

Le script produit :
- `eval/resultats_32.json` : résultats structurés par question, système et LLM seul ;
- `eval/resultats_32.md` : version lisible des résultats.

Le script conserve les caches pour éviter de refaire les appels déjà effectués. En cas de quota Groq, les questions non exécutées sont identifiées comme telles ; elles ne doivent pas être comptées comme des réponses incorrectes. Les erreurs techniques doivent également être distinguées des refus juridiques.

## 5. Critères et indicateurs

Les résultats doivent être analysés séparément pour les deux systèmes.

| Dimension | Indicateur / vérification | Interprétation |
|---|---|---|
| Couverture d'exécution | Questions terminées / 32 | Distingue les résultats réellement obtenus des questions non exécutées |
| Justesse de la réponse | Nombre de réponses jugées correctes / nombre de réponses corrigées | La correction doit s'appuyer sur une grille et les références attendues |
| Qualité des citations | Citations correctes, inattendues ou absentes par rapport aux références annotées | Vérifie si les articles cités correspondent aux références de la question |
| Respect temporel | Version applicable à la date des faits ; article abrogé correctement écarté | Détecte l'utilisation d'une version postérieure ou d'une disposition abrogée |
| Refus hors corpus | Questions hors corpus correctement refusées / 4 | Mesure la capacité à ne pas inventer une règle absente du corpus |
| Refus à tort | Questions dans le corpus refusées à tort / 28 | Mesure les refus injustifiés |
| Coût d'inférence | Nombre d'appels LLM et cache hit/miss | Permet de décrire les appels réellement effectués |

Les champs calculés automatiquement par `run_all.py` (citations, refus, versions, erreurs et appels) constituent des éléments d'analyse. Ils ne remplacent pas une correction humaine de la justesse juridique de chaque réponse.

## 6. Résultats de recherche déjà disponibles

Les résultats suivants concernent uniquement la recherche des articles sur les 32 questions. Ils ne représentent pas les scores de justesse des réponses générées.

| Méthode de recherche | Hit@5 | MRR | Recall@5 | Questions hors corpus refusées | Refus à tort |
|---|---:|---:|---:|---:|---:|
| BM25 | 82 % | 0,66 | 77 % | 100 % | 14 % |
| Recherche sémantique (bge-m3) | 96 % | 0,85 | 89 % | 50 % | 0 % |

Ces chiffres sont ceux déjà consignés dans le journal du projet. Ils doivent être conservés dans une sous-section « Recherche documentaire » et ne pas être mélangés avec les résultats de la comparaison Jurideazor / LLM seul.

## 7. Résultats de la comparaison des réponses — exécution du 11/12/2026

Fichier analysé : `eval/resultats_32.json`, généré le 11/12/2026 à 20:39:21 UTC. Modèle : `openai/gpt-oss-120b`, température 0. Le quota n'a pas été atteint.

### Couverture et métriques automatiques

| Indicateur | Jurideazor | LLM seul |
|---|---:|---:|
| Questions exécutées | 32/32 | 32/32 |
| Appels LLM réellement effectués | 5 | 5 |
| Réponses réutilisées depuis le cache | 24 | 27 |

| Indicateur Jurideazor | Résultat |
|---|---:|
| Citations de référence correctes | 35/44 |
| Rappel des citations de référence | 79,55 % |
| Précision des citations de référence | 62,5 % |
| Refus corrects hors corpus | 3/4 |
| Refus à tort dans le corpus | 0/28 |
| Vérification automatique des versions datées | 4/5 |

Les quatre questions hors corpus sont Q10, Q18, Q19 et Q20. Le JSON enregistre trois refus corrects et aucun refus à tort. Pour les cinq questions datées, quatre sont marquées `correcte` par le contrôle automatique et une, Q31, reste `à_verifier` : les articles 22 et 31 sont indiqués comme manquants dans la couverture temporelle.

### Point à vérifier — Q31 (heures supplémentaires en 1995)

- L'annotation attend les articles 22 et 31. La version 1990 de l'article 22 est bien présente dans `versions.json` : du 25/04/1990 au 12/03/1997, avec une durée légale de 44 heures par semaine. Elle était donc applicable à la date de la question (01/06/1995).
- La réponse de Jurideazor indique une limite de 20 % de la durée légale hebdomadaire et cite l'article 31, mais ne cite pas l'article 22. Le calcul à partir des 44 heures de l'article 22 donne 8,8 heures supplémentaires par semaine (0,20 × 44), sous réserve de confirmer la rédaction exacte de l'article 31 applicable en 1995.
- Le texte de l'article 31 présent dans `articles.json` ne suffit pas à établir sa version historique : l'article 31 a été modifié par l'ordonnance 96-21 et n'est pas suivi dans `versions.json`. La vérification automatique de Q31 reste donc `à_verifier` ; il ne faut pas présenter 8,8 heures comme un résultat juridiquement validé avant comparaison du texte original de 1990 et de sa modification de 1996.
- Le LLM seul répond « 10 heures » et ajoute un plafond global de 48 heures ; ces éléments ne sont pas justifiés par les références attendues dans le jeu de test et doivent être vérifiés sur le texte officiel avant toute notation humaine.

### Interprétation et limites

- Les deux systèmes ont été exécutés sur les 32 questions ; aucune limite de quota n'a interrompu cette exécution.
- Les statuts `ok` indiquent une exécution technique réussie, pas une réponse juridiquement correcte.
- Les métriques de citations sont calculées par rapport aux références annotées. Elles ne constituent pas une correction complète de la qualité juridique du texte généré.
- Le JSON ne contient pas de score global de justesse des réponses ni de correction humaine systématique des 32 réponses. **Aucun taux de réponses juridiquement correctes ne peut donc être annoncé à partir de ce fichier seul.**
- La comparaison qualitative des réponses Jurideazor / LLM seul doit être complétée par une grille de correction humaine, en signalant les erreurs factuelles, les références inventées et les réponses incomplètes.

### Règles de publication des chiffres

- Indiquer le numérateur et le dénominateur avec chaque pourcentage.
- Distinguer les réponses générées des réponses réellement corrigées.
- Ne pas assimiler les statuts techniques `ok` à la justesse juridique.
- Signaler Q31 comme contrôle temporel à vérifier.
- Conserver la date d'exécution, le modèle, la température et les informations de cache.

## 8. Limites

- Le jeu de 32 questions constitue un échantillon de test construit pour le périmètre du projet ; il ne représente pas toutes les questions possibles en droit du travail algérien.
- Les références annotées servent de base à l'évaluation, mais une réponse juridiquement correcte peut nécessiter une lecture du texte officiel et de son contexte.
- Le LLM seul ne dispose d'aucun document du corpus ; la comparaison mesure donc l'apport global du pipeline documentaire et des contrôles, et non le seul effet d'un prompt.
- Les caches peuvent réduire le nombre d'appels réellement envoyés à l'API ; ils doivent être pris en compte lors de la description de l'exécution.
- Les scores de recherche et les scores de justesse des réponses mesurent des étapes différentes et doivent être présentés séparément.

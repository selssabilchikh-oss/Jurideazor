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

## 7. Résultats de la comparaison des réponses

**À compléter après réception et vérification de `eval/resultats_32.json` et `eval/resultats_32.md`.** Aucun score de justesse globale n'est indiqué ici tant que les 32 exécutions et la correction correspondante ne sont pas disponibles.

| Indicateur | Jurideazor | LLM seul |
|---|---:|---:|
| Questions exécutées | À compléter | À compléter |
| Réponses correctes | À compléter | À compléter |
| Taux de réponses correctes | À compléter | À compléter |
| Refus corrects parmi les 4 questions hors corpus | À compléter | À compléter |
| Refus à tort parmi les 28 questions dans le corpus | À compléter | À compléter |
| Erreurs techniques / questions non exécutées | À compléter | À compléter |
| Nombre d'appels LLM | À compléter | À compléter |

### Règles de publication des chiffres

- Indiquer le numérateur et le dénominateur avec chaque pourcentage.
- Ne pas compter une question interrompue par une limite de quota comme un refus ou une réponse incorrecte.
- Distinguer les réponses générées des réponses réellement corrigées.
- Signaler les questions pour lesquelles la correction humaine est encore en attente.
- Conserver la date d'exécution, le modèle et la version du prompt utilisés.

## 8. Limites

- Le jeu de 32 questions constitue un échantillon de test construit pour le périmètre du projet ; il ne représente pas toutes les questions possibles en droit du travail algérien.
- Les références annotées servent de base à l'évaluation, mais une réponse juridiquement correcte peut nécessiter une lecture du texte officiel et de son contexte.
- Le LLM seul ne dispose d'aucun document du corpus ; la comparaison mesure donc l'apport global du pipeline documentaire et des contrôles, et non le seul effet d'un prompt.
- Les caches peuvent réduire le nombre d'appels réellement envoyés à l'API ; ils doivent être pris en compte lors de la description de l'exécution.
- Les scores de recherche et les scores de justesse des réponses mesurent des étapes différentes et doivent être présentés séparément.

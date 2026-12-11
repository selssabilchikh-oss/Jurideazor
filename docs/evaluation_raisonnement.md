# Évaluation du raisonnement

## 1. Méthode

### Grille
Grille complète : `docs/grille_evaluation.md`. 10 questions (Karim, CQ4 à CQ9, Q21, Q25, Q28). Une réponse est **correcte** seulement si tous les éléments obligatoires sont présents et qu'elle ne contient aucune erreur grave. Le LLM seul est jugé avec la même grille, sur 9 questions (CQ8 exclue).

### Procédure
- Réponses à corriger : `eval/resultats_raisonnement.json` / `.md`.
- Deux correctrices indépendantes (Selssabil, Nada) remplissent chacune la grille sans voir les notes de l'autre.
- On compare les 19 jugements (10 système + 9 LLM seul). Chaque désaccord est discuté et la décision est écrite avec sa raison.

## 2. Résultats

| Id | Système : correctrice A | Système : correctrice B | Système : décision finale | LLM seul : correctrice A | LLM seul : correctrice B | LLM seul : décision finale |
|---|---|---|---|---|---|---|
| Karim | | | | | | |
| CQ4 | | | | | | |
| CQ5 | | | | | | |
| CQ6 | | | | | | |
| CQ7 | | | | | | |
| CQ8 | | | | — | — | — |
| CQ9 | | | | | | |
| Q21 | | | | | | |
| Q25 | | | | | | |
| Q28 | | | | | | |
| **Total** | | | **k / 10** | | | **k / 9** |

Accord entre correctrices : **k / 19**.

## 3. Désaccords et décision

| Id | Système / LLM seul | Correctrice A | Correctrice B | Discussion | Décision finale |
|---|---|---|---|---|---|
| | | | | | |

## 4. Limites
Voir `docs/grille_evaluation.md`, section 7.

## 5. Évaluation étendue sur 32 questions

Le protocole de l'évaluation comparative du jeu complet est décrit séparément dans [`docs/protocole_evaluation_32.md`](protocole_evaluation_32.md). Il compare Jurideazor au même modèle utilisé seul, sans documents, et distingue les résultats de recherche des résultats de justesse des réponses.

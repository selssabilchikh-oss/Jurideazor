# Appels au LLM

Ce document recense les scripts qui communiquent directement avec le modèle
de langage Groq dans le projet Jurideazor.

## 1. Scripts qui appellent directement le LLM

| Script | Fonctionnement |
|---|---|
| `src/rag/repondre.py` | Génère les réponses de Jurideazor à partir des résultats de recherche et du contexte juridique. |
| `src/rag/llm_seul.py` | Génère une réponse directement avec Groq, sans documents juridiques ni RAG. |
| `eval/eval_raisonnement.py` | Compare Jurideazor au LLM seul sur 10 questions système ; 9 questions sont applicables à la comparaison avec le LLM seul. |
| `eval/run_all.py` | Compare Jurideazor au LLM seul sur les 32 questions du jeu d'évaluation. |

## 2. Gestion du cache dans `repondre.py`

La fonction `generate_answer()` applique les règles suivantes :

- Cache hit : 0 appel au LLM ; la réponse existante est réutilisée.
- Cache miss : 1 appel au LLM ; la réponse générée est enregistrée dans le cache.
- `force=True` : la génération est relancée, avec 1 appel au LLM.

Chaque génération utilise le modèle configuré dans le script et `temperature=0`.

### Cas des questions libres : `repondre_question()`

La fonction `repondre_question(question, date=None, langue="fr", force=False)`
gère les questions libres. Le nombre d'appels au LLM dépend du résultat de
la recherche et de l'état du cache :

- Question acceptée, sans réponse en cache : 1 appel à Groq pour générer la réponse.
- Question hors corpus : 0 appel ; le système refuse de répondre avant la génération.
- Réponse déjà présente dans le cache : 0 appel ; la réponse existante est réutilisée.

Après la génération, le système vérifie les citations de la réponse.

## 3. Scripts d'évaluation

### `eval/eval_raisonnement.py`

Ce script compare les réponses de Jurideazor à celles du LLM seul sur 10 questions :

- Jurideazor est exécuté sur les 10 questions.
- Le LLM seul est évalué sur 9 questions applicables ; une question est exclue de cette comparaison.
- Les résultats et les appels sont comptabilisés séparément pour les deux systèmes.
- Les réponses du LLM seul sont mises en cache. Les appels réellement effectués dépendent donc des réponses déjà disponibles dans le cache.
- L'option `--force` permet de relancer les générations sans réutiliser les réponses en cache.
- L'option `--system-only` permet d'exécuter uniquement Jurideazor, sans les appels du LLM seul.
- En cas de limite de quota Groq (HTTP 429), l'évaluation arrête les appels concernés.

### `eval/run_all.py`

Ce script réalise une évaluation comparative sur les 32 questions de `eval/questions.json` :

- Jurideazor traite les 32 questions.
- Le LLM seul traite les mêmes questions, sans documents juridiques, avec le préfixe `En droit du travail algérien :`.
- Jurideazor utilise le cache natif de `repondre_question()` ; le LLM seul utilise un cache dédié, stocké dans le même répertoire (`rag.CACHE_DIR`), avec des clés distinctes.
- Les résultats indiquent séparément le nombre d'appels LLM et les cache hits de chaque système.
- Sans `--force`, les réponses déjà présentes dans le cache sont réutilisées.
- Avec `--force`, les caches sont ignorés et les réponses sont régénérées.
- En cas de quota Groq (HTTP 429), l'exécution s'arrête proprement. Une nouvelle exécution sans `--force` permet de reprendre en réutilisant les réponses déjà enregistrées.

Les nombres 10 + 9 et 32 + 32 correspondent aux questions traitées par les évaluations,
et non à un nombre garanti d'appels API à chaque exécution. Le nombre réel d'appels
dépend du cache, des réponses qui ne nécessitent pas de génération et des limites
de quota de Groq.

## 4. Scripts sans appel direct au LLM

| Script / catégorie | Nombre d'appels directs |
|---|---:|
| `src/rag/trace.py` | 0 |

`trace.py` lit la chaîne de raisonnement et le cache existant ; il ne génère pas de réponse.

## 5. Bilan

Les scripts principaux qui déclenchent des appels à Groq sont :

- `src/rag/repondre.py`
- `src/rag/llm_seul.py`
- `eval/eval_raisonnement.py`
- `eval/run_all.py`

Le nombre total d'appels réellement effectués dépend du nombre de générations,
des réponses déjà présentes dans le cache et des éventuelles limites de quota.

Ce document décrit le comportement du code. Il ne représente pas un compteur
historique des appels réellement effectués auprès de Groq.

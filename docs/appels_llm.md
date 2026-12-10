# Appels au LLM

Ce document recense les scripts qui communiquent directement avec le modèle
de langage Groq dans le projet Jurideazor.

## 1. Scripts qui appellent directement le LLM

| Script | Nombre d'appels | Fonctionnement |
|---|---:|---|
| `src/rag/repondre.py` | 1 par génération | Un appel à Groq lorsque la réponse n'est pas disponible dans le cache. |
| `src/rag/llm_seul.py` | 1 par exécution | Un appel direct à Groq, sans documents juridiques ni RAG. |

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

## 3. Scripts sans appel direct au LLM

| Script / catégorie | Nombre d'appels directs |
|---|---:|
| `src/rag/trace.py` | 0 |
| Scripts Python présents dans `eval/` | 0 |

`trace.py` lit la chaîne de raisonnement et le cache existant ; il ne génère pas de réponse.

## 4. Bilan

Deux scripts contiennent un appel direct à l'API Groq :
- `src/rag/repondre.py`
- `src/rag/llm_seul.py`

Le nombre total d'appels réellement effectués dépend du nombre de générations,
des réponses déjà présentes dans le cache et des exécutions de `llm_seul.py`.

Ce document décrit le comportement du code. Il ne représente pas un compteur
historique des appels réellement effectués auprès de Groq.

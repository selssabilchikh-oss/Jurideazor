# Présentation — Recherche, Chaînes et Prompt
## Jurideazor — Partie d'Ikram

---

## Slide 1 — Architecture générale

- Question de l'utilisateur en français ou en arabe.
- Recherche des articles juridiques dans le corpus.
- Recherche combinée : BM25 + recherche sémantique.
- Construction des chaînes de raisonnement et sélection des versions applicables.
- Construction du prompt à partir des preuves disponibles.
- Génération de la réponse par le LLM.
- Vérification des citations par Python.

**À dire :**

« Jurideazor suit un pipeline qui relie la recherche documentaire, le raisonnement juridique et la génération contrôlée d'une réponse. Le LLM intervient après la préparation des preuves. »

---

## Slide 2 — Recherche lexicale : BM25

- Méthode de recherche basée sur les mots de la question et des articles.
- Normalisation du français et de l'arabe.
- Suppression des signes de ponctuation et des diacritiques arabes.
- Construction d'un index BM25 par langue.
- Classement des articles selon leur score de pertinence.

**À dire :**

« BM25 est utile lorsque la question contient des termes juridiques précis. La normalisation permet de réduire les différences d'écriture et d'améliorer la recherche en français et en arabe. »

---

## Slide 3 — Recherche sémantique et recherche combinée

### Recherche sémantique
- Modèle d'embeddings : BAAI/bge-m3.
- Encodage des articles et de la question en vecteurs.
- FAISS avec IndexFlatIP.
- Embeddings normalisés : le produit scalaire correspond à la similarité cosinus.
- Seuil sémantique : 0,525.

### Recherche combinée
- Interrogation de BM25 et du moteur sémantique.
- Seuil BM25 combiné : 9,5 en français et 10 en arabe.
- Seuil de sécurité sémantique : 0,65.
- Priorité aux résultats sémantiques, puis ajout des résultats BM25 ; déduplication par identifiant du texte et numéro d'article. Aucun score fusionné ni reclassement global.
- Suppression des doublons et conservation des cinq premiers articles distincts.
- Filtrage des demandes relevant explicitement du droit français.

### Résultats sur le jeu de test

| Indicateur | BM25 | Sémantique | Combinée |
|---|---:|---:|---:|
| Hit@5 | 82 % | 96 % | 96 % |
| MRR | 0,66 | 0,85 | 0,85 |
| Recall@5 | 77 % | 89 % | 89 % |
| Precision@5 | 21 % | 27 % | 27 % |
| Hors corpus refusées | 100 % | 50 % | 75 % |
| Faux refus | 14 % | 0 % | 0 % |

**À dire :**

« La recherche combinée profite de la complémentarité entre les mots-clés et le sens. Sur notre jeu de test, elle conserve les performances de la recherche sémantique et refuse trois questions hors corpus sur quatre. Il ne s'agit pas d'une addition mathématique des scores : les résultats sémantiques sont prioritaires, puis les résultats BM25 complètent la liste. »

**Limite :** Q18 reste acceptée alors qu'elle est hors corpus. Les résultats sont expérimentaux et concernent 32 questions seulement.

---

## Slide 4 — Chaînes de raisonnement

- Fichier principal : `src/reasoning/chaines.py`.
- Exploitation du graphe juridique `graphe.json`.
- Exploitation des versions dans `versions.json`.
- Parcours des relations entre textes, articles et notions.
- Prise en compte des dates et des versions applicables.
- Production de preuves et signalement des informations manquantes.

### Exemple : cas KARIM

- Début : 01/03/1995.
- Fin : 01/07/1998.
- Contrat déclaré : CDD.
- Poste : permanent.
- Renouvellements successifs.
- Ancienneté calculée : 3 ans et 4 mois.
- Articles examinés : 12, 14 et 73-2 à 73-6.

**Résultat :**

Le système identifie les dispositions pertinentes, mais ne fixe pas la durée du préavis lorsque la convention collective nécessaire n'est pas disponible dans le corpus.

**À dire :**

« La chaîne de raisonnement exploite les relations du graphe et les versions historiques. Dans le cas KARIM, elle calcule l'ancienneté et identifie les articles pertinents, mais elle signale que la durée du préavis ne peut pas être déterminée avec les seules données disponibles. »

---

## Slide 5 — Règles juridiques déterministes

Fichier : `src/reasoning/regles.py`

| Fonction | Rôle |
|---|---|
| `version_en_vigueur()` | Recherche la version applicable à une date |
| `est_abroge()` | Vérifie l'abrogation d'un article |
| `texte_prevaut()` | Compare le rang juridique de deux textes |
| `anciennete()` | Calcule années, mois et jours |

### Règle temporelle

`date_debut <= date_reference < date_fin`

La version doit avoir le statut `disponible` et respecter l'intervalle : `date_debut <= date_reference < date_fin`. Si `date_fin` est absente, la période reste ouverte.

**À dire :**

« Les opérations sensibles aux dates sont réalisées par des fonctions Python déterministes. Cela permet de séparer les calculs et les règles vérifiables de la génération linguistique du LLM. »

---

## Slide 6 — Construction du Prompt

Deux prompts principaux :

### Évaluation
`jurideazor-evaluation-v4`

- Question et identifiant.
- Preuves issues de la chaîne de raisonnement.
- Écarts entre les éditions arabe et française.
- Instructions adaptées à la langue.
- Réponse structurée en quatre parties.

### Question libre
`jurideazor-question-libre-v2`

Le prompt contient :
- Question et date de référence.
- Articles retenus et leurs versions.
- Articles écartés car abrogés.
- Calculs réalisés par Python.
- Hiérarchie des textes.
- Écarts entre les éditions arabe et française.

### Contraintes imposées au LLM

- Utiliser uniquement les articles fournis.
- Ne pas inventer de références, dates, durées ou montants.
- Distinguer les faits établis des incertitudes.
- Signaler les informations manquantes.
- Renvoyer un JSON structuré pour les questions libres.

**À dire :**

« Le prompt ne contient pas seulement la question. Il contient également les preuves juridiques, les versions temporelles et les limites connues. Il encadre le LLM pour qu'il réponde à partir du corpus. »

---

## Slide 7 — Génération et vérification

### Génération
- Modèle : `openai/gpt-oss-120b`.
- Fournisseur API : Groq.
- `temperature = 0`.
- Cache pour éviter les appels répétés.
- Sortie JSON structurée pour le pipeline de question libre.

### Vérification avec `verifier.py`

Chaque citation est contrôlée :

1. L'article existe dans le graphe.
2. L'article a été envoyé au LLM.
3. La version applicable est recherchée.
4. L'abrogation est contrôlée.
5. Les articles mentionnés dans le texte mais absents des citations vérifiées sont signalés.

Si aucune version datée n'est disponible, la citation peut être conservée avec un avertissement explicite. En revanche, une citation inexistante, non transmise au LLM ou abrogée est rejetée.

**À dire :**

« Le LLM propose une réponse et ses citations. Le vérificateur Python contrôle ensuite les références. Le système ne considère donc pas automatiquement toute citation générée comme valide. »

---

## Démonstration — Interface Qualité du système

1. Ouvrir la page Qualité du système.
2. Présenter la comparaison des réponses brutes.
3. Montrer les dix questions évaluées.
4. Comparer les réponses du système avec celles du LLM seul.
5. Présenter le cas KARIM : références juridiques et limites de la réponse.
6. Montrer CQ8 : le LLM seul n'est pas applicable à cette question.

**Point de vigilance :**

La comparaison brute illustre les différences entre les deux approches. Elle ne constitue pas, à elle seule, une preuve de correction juridique. Les appels déjà enregistrés sont réutilisés : aucune nouvelle évaluation n'est nécessaire pour cette démonstration.

---

## Conclusion

- La recherche combinée améliore le contrôle des questions hors corpus.
- Les chaînes exploitent le graphe et les versions historiques.
- Les règles déterministes assurent les calculs et les contrôles temporels.
- Le prompt encadre la génération à partir des preuves.
- Le vérificateur contrôle les citations et signale les limites.

**Message final :**

« L'objectif de Jurideazor n'est pas seulement de générer une réponse, mais de produire une réponse traçable, fondée sur les textes disponibles et capable de reconnaître ses propres limites. »

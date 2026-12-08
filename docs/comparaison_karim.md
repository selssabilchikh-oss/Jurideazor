# Comparaison LLM seul / RAG — Cas Karim

## 1. Objectif

Cette comparaison évalue qualitativement les réponses produites par un LLM seul et par le système RAG de Jurideazor à partir du même cas Karim.

L'objectif est de vérifier si l'accès au corpus juridique algérien améliore la pertinence des articles cités, la prise en compte des versions historiques et la gestion des incertitudes.

## 2. Protocole d'évaluation

### LLM seul

- Modèle : `openai/gpt-oss-120b` via Groq.
- Température : 0.
- Documents juridiques fournis : aucun.
- Deux essais ont été réalisés :
  - Essai 1 : la question ne précisait pas le pays applicable.
  - Essai 2 : la question précisait le droit algérien.

### Système RAG

- Modèle : `openai/gpt-oss-120b`.
- Chaîne utilisée : `chaine_karim()`.
- Nombre d'appels LLM : 1.
- Cache utilisé : non.
- Réponse générée le 04/12/2026.

**Limite méthodologique :** les deux essais LLM seul ne constituent pas un benchmark quantitatif contrôlé. Les formulations des questions diffèrent et l'évaluation porte ici sur un seul cas. Aucun taux de précision global ne peut donc être déduit de ces résultats.

## 3. Comparaison des réponses

| Critère | LLM seul — Essai 1 | LLM seul — Essai 2 | RAG Jurideazor |
|---|---|---|---|
| Juridiction | Réponse fondée sur le droit français | Droit algérien annoncé | Droit algérien |
| Sources juridiques | Code du travail français | Références algériennes parfois non vérifiables | Articles du corpus, notamment 12, 14 et 73-5 |
| Article 12 | Non traité selon le droit algérien | Présentation incorrecte ou insuffisamment justifiée | Prise en compte des cas légaux et de leur évolution |
| Requalification en CDI | Non traitée selon la loi 90-11 | Affirmations insuffisamment fondées | Mobilisation de l'article 14, sous réserve d'établir une violation |
| Préavis | Références françaises | Durée chiffrée non justifiée par le corpus | Pas de durée inventée ; renvoi aux conventions collectives |
| Incertitudes | Juridiction supposée | Plusieurs affirmations présentées avec assurance | Limites et informations manquantes signalées |
| Conseils juridiques | Réponse hors du cadre algérien | Conseils pratiques non suffisamment étayés | Réponse plus prudente et limitée aux éléments disponibles |

## 4. Erreurs et limites observées dans les réponses LLM seul

### Essai 1 : juridiction non précisée

Le modèle répond en mobilisant le droit français, notamment le Code du travail français et le Conseil de prud'hommes.

Cette réponse ne permet pas de traiter correctement un cas relevant du droit algérien. Elle montre l'importance de préciser la juridiction applicable ou de demander une clarification lorsque celle-ci est absente.

### Essai 2 : droit algérien précisé

Malgré la précision de la juridiction, plusieurs affirmations ne sont pas suffisamment appuyées par le corpus du projet :

- Les articles 13 à 15 sont présentés comme des références relatives au CDD, alors que le texte consolidé consulté indique que l'article 13 concerne le travail à temps partiel, l'article 14 la requalification en CDI en cas de violation de la loi et l'article 15 l'âge minimum d'admission au travail.
- Des références à plusieurs textes modificatifs sont avancées sans validation suffisante dans les sources du projet.
- Certaines modifications importantes, notamment l'ordonnance 96-21, ne sont pas correctement prises en compte dans l'analyse de l'article 12.
- Des références jurisprudentielles sont mentionnées sans pouvoir être vérifiées dans le corpus.
- Des durées et montants d'indemnisation sont avancés sans source vérifiable dans les documents consultés.
- La réponse donne des conseils pratiques qui dépassent les informations établies par le corpus.

Ces observations concernent la réponse générée et les documents actuellement disponibles dans le projet ; elles ne constituent pas une analyse exhaustive de toute la législation algérienne.

## 5. Apport du RAG

### 5.1. Prise en compte de l'évolution de l'article 12

Le cas Karim commence le 01/03/1995 et prend fin le 01/07/1998.

Le RAG distingue les versions de l'article 12 :

- En 1995, la version applicable comporte quatre cas de recours au CDD.
- Après la modification introduite par l'ordonnance 96-21, le texte consolidé comporte un cinquième cas relatif aux activités ou emplois à durée limitée ou temporaires par nature.

Cette distinction évite d'appliquer rétroactivement à la situation de 1995 une formulation postérieure.

Le poste est décrit comme permanent. Toutefois, les faits disponibles ne permettent pas d'exclure automatiquement tous les autres motifs légaux possibles. La conclusion doit donc rester conditionnelle : si aucun autre motif prévu par l'article 12 ne justifiait le CDD, sa conclusion pouvait être irrégulière.

### 5.2. Requalification en CDI

L'article 14 prévoit qu'un contrat conclu pour une durée déterminée en infraction aux dispositions de la loi est considéré comme un contrat à durée indéterminée.

Le RAG mobilise cet article sans présenter la requalification comme certaine lorsque la violation de l'article 12 n'est pas entièrement établie.

Une limite demeure : les métadonnées historiques disponibles ne permettent pas de confirmer précisément la période d'application de la version de l'article 14 utilisée.

### 5.3. Préavis

L'article 73-5 prévoit que la durée minimale du préavis est fixée par les conventions collectives pour le travailleur qui n'a pas commis de faute grave.

Le corpus consulté ne contient pas la convention collective applicable au cas Karim. Le RAG évite donc d'inventer une durée chiffrée.

### 5.4. Procédure de licenciement

Le texte consolidé consulté contient également des dispositions relatives à la procédure de licenciement :

- Article 73-2 : procédure disciplinaire, notification écrite de la décision de licenciement et audition du travailleur.
- Article 73-3 : présomption de licenciement abusif en cas de licenciement individuel contraire à la loi.
- Article 73-4 : conséquences judiciaires prévues selon la nature de la violation.

La réponse RAG ne développe pas suffisamment ces dispositions. De plus, les faits disponibles ne permettent pas d'établir avec certitude que le licenciement de Karim était disciplinaire.

Il faut aussi distinguer l'absence de motif écrit déclaré dans les faits de l'absence de notification écrite de la décision de licenciement : ces deux éléments ne sont pas nécessairement équivalents.

Enfin, le texte consolidé ne suffit pas, à lui seul, à établir la version historique exacte de chaque article pour les dates du cas.

## 6. Synthèse : forces et limites du RAG

### Points forts

- Meilleure prise en compte de la juridiction algérienne.
- Mobilisation d'articles pertinents du corpus.
- Distinction entre les versions historiques de l'article 12.
- Réponse plus prudente lorsque les informations sont insuffisantes.
- Absence de durée de préavis inventée en l'absence de convention collective vérifiée.
- Signalement de certaines limites documentaires.

### Limites

- Métadonnées historiques insuffisantes pour confirmer certaines versions, notamment celles des articles 14 et 73.

- Absence de convention collective permettant de calculer le préavis.
- Informations factuelles insuffisantes pour établir définitivement tous les motifs du CDD et la nature du licenciement.
- Analyse trop limitée des articles 73-2 à 73-4 dans la réponse produite.
- Le RAG reste dépendant de la qualité, de la couverture et de la datation du corpus.


#### Limite supplémentaire — Couverture historique des articles 14 et 73

Une vérification de `data/processed/versions.json` montre qu'aucune entrée historique structurée n'est disponible pour les articles 14, 73, 73-2, 73-3, 73-4 et 73-5.

Ces articles sont néanmoins présents dans le texte de base `data/processed/loi_90_11.txt`. Le système RAG peut donc retrouver leur contenu, mais le corpus ne fournit pas, via `versions.json`, les métadonnées nécessaires pour établir précisément leurs périodes de validité et vérifier leurs éventuelles modifications.

Cette limite est particulièrement importante pour le cas Karim, qui concerne les années 1995–1998. Il convient donc de distinguer la disponibilité du texte d'un article de la vérification historique de sa version applicable.

**Amélioration proposée :** compléter les métadonnées historiques de ces articles après vérification des textes officiels modificatifs, sans présumer qu'ils ont été modifiés.

## 7. Conclusion

Sur le cas Karim, le RAG apporte une amélioration qualitative par rapport au LLM seul : il oriente la réponse vers le droit algérien, mobilise des articles présents dans le corpus, tient compte de l'évolution de l'article 12 et signale certaines informations manquantes.

Cependant, le RAG ne garantit pas une réponse juridiquement définitive. Les limites des métadonnées historiques, l'absence de convention collective et les informations incomplètes sur le licenciement empêchent de conclure avec certitude sur tous les aspects du cas.

Cette comparaison met donc en évidence l'intérêt du RAG pour améliorer la pertinence et la traçabilité des réponses, tout en montrant que la fiabilité dépend également de la qualité du corpus et de la validation juridique des sources.

Aucun taux de précision chiffré n'est avancé : un seul cas et deux essais non contrôlés ne suffisent pas à produire une mesure quantitative fiable.

## 8. Documents du projet utilisés

- `docs/llm_seul.md`
- `docs/llm_seul_reponse.md`
- `docs/llm_seul_reponse_dz.md`
- `docs/reponse_karim.md`
- `data/processed/loi_90_11.txt`
- `docs/versions.md`

# Rapport de la partie d'Ikram

## 1. Recherche combinée

### Objectif

L'objectif de la recherche combinée est de retrouver les articles pertinents de la loi 90-11 à partir d'une question posée en français ou en arabe.

Elle combine deux méthodes de recherche :
- BM25 : recherche lexicale basée sur les termes de la question et des documents.
- Recherche sémantique : recherche basée sur la similarité de sens entre la question et les articles.

L'objectif est d'améliorer la pertinence des résultats tout en évitant de répondre aux questions qui ne relèvent pas du corpus juridique disponible.

### Fonctionnement

La recherche combinée utilise les scores BM25 et sémantiques avec des seuils de décision calibrés.

Les seuils utilisés sont :
- Seuil sémantique : `0.525`.
- Seuil BM25 en français : `9.5`.
- Seuil BM25 en arabe : `10.0`.
- Seuil de sécurité sémantique : `0.65`.

La recherche combinée refuse une question lorsque :
- Le score sémantique est inférieur à `0.525`.
- BM25 refuse la question et le score sémantique est inférieur à `0.65`.

Un contrôle de juridiction filtre également les demandes qui concernent explicitement le droit français.

Après le contrôle des seuils, les résultats sémantiques sont placés en priorité, puis les résultats BM25 sont ajoutés. Les doublons sont supprimés à partir de l'identifiant du texte et du numéro d'article, jusqu'à obtenir au maximum K articles distincts. Il ne s'agit donc pas d'une fusion arithmétique des scores ni d'un reclassement global des résultats.

### Pourquoi combiner les deux méthodes ?

BM25 est efficace pour retrouver des termes juridiques précis, mais il peut manquer des articles lorsque la question utilise une formulation différente de celle du texte juridique.

La recherche sémantique comprend mieux le sens de la question, même lorsque les mots utilisés ne sont pas identiques à ceux de l'article. Cependant, elle peut accepter certaines questions qui ne sont pas couvertes par le corpus.

La combinaison cherche donc à profiter de la complémentarité des deux méthodes : la précision lexicale de BM25 et la compréhension du sens de la recherche sémantique.

### Résultats de l'évaluation

L'évaluation a été réalisée sur 32 questions : 28 questions appartenant au périmètre du corpus et 4 questions hors corpus.

| Indicateur | BM25 | Sémantique | Combinée |
|---|---:|---:|---:|
| Hit@5 | 82 % | 96 % | 96 % |
| MRR | 0,66 | 0,85 | 0,85 |
| Recall@5 | 77 % | 89 % | 89 % |
| Precision@5 | 21 % | 27 % | 27 % |
| Questions hors corpus refusées | 100 % | 50 % | 75 % |
| Faux refus | 14 % | 0 % | 0 % |

La recherche combinée obtient les mêmes résultats de récupération que la recherche sémantique sur ce jeu de test : Hit@5 de 96 % et MRR de 0,85.

Son apport principal concerne le contrôle des questions hors corpus : elle en refuse 3 sur 4, soit 75 %, contre 50 % pour la recherche sémantique seule. Aucun faux refus n'est observé parmi les 28 questions appartenant au périmètre du test.

### Calibration et analyse des cas

Les seuils ont été ajustés après l'évaluation initiale et l'observation d'un faux refus sur une question concernant la durée légale hebdomadaire du travail.

Après ajustement, les deux formulations testées sur cette durée, avec et sans date, sont acceptées.

Trois questions hors corpus restent correctement refusées : Q10, Q19 et Q20. En revanche, Q18 n'est toujours pas refusée. Cela montre que la détection des questions hors corpus reste perfectible.

Les résultats détaillés par question et les rangs des articles retrouvés sont disponibles dans `docs/recherche_resultats.md`. Les résultats du top-5 sont enregistrés dans `eval/resultats/`.

### Limites

- Les résultats sont mesurés sur un jeu de test limité à 32 questions.
- Une question hors corpus, Q18, n'est pas refusée.
- Les seuils peuvent dépendre de la formulation des questions et du contenu du corpus.
- Les résultats de recherche ne prouvent pas, à eux seuls, que la réponse finale générée est juridiquement correcte.
- Une validation sur un corpus et un jeu de questions indépendants reste nécessaire pour mesurer la généralisation.

### Conclusion

La recherche combinée offre un bon compromis entre la récupération des articles pertinents et le refus des questions hors corpus. Sur le jeu de test actuel, elle conserve les performances de la recherche sémantique et améliore le taux de refus des questions hors corpus, sans faux refus parmi les questions pertinentes.

Ces résultats restent expérimentaux et doivent être confirmés par des évaluations complémentaires.

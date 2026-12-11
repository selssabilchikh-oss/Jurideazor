# Résultats de l’évaluation — 32 questions

- Date d’exécution : 2026-12-11T20:39:21+00:00
- Modèle : `openai/gpt-oss-120b`
- Température : 0
- Questions : 32
- Exécution Jurideazor : 32/32
- Exécution LLM seul : 32/32
- Limite de quota atteinte : non

## Indicateurs

| Indicateur | Résultat |
|---|---:|
| Citations de référence correctes | 35/44 |
| Rappel des citations de référence | 79.55% |
| Précision des citations de référence | 62.50% |
| Refus corrects hors corpus | 3/4 |
| Refus à tort dans le corpus | 0/28 |
| Vérifications automatiques des versions datées | 4/5 |
| Appels LLM — Jurideazor | 5 |
| Appels LLM — baseline | 5 |
| Cache hits — Jurideazor | 24 |
| Cache hits — baseline | 27 |

## Détail par question

| ID | Langue | Références attendues | Statut Jurideazor | Statut LLM seul | Citations correctes |
|---|---|---|---|---|---|
| Q01 | fr | loi:90-11/art:33 | ok | ok | loi:90-11/art:33 |
| Q02 | fr | loi:90-11/art:33 | ok | ok | loi:90-11/art:33 |
| Q03 | fr | loi:90-11/art:10, loi:90-11/art:11, loi:90-11/art:8, loi:90-11/art:9 | ok | ok | loi:90-11/art:10, loi:90-11/art:11, loi:90-11/art:8, loi:90-11/art:9 |
| Q04 | fr | loi:90-11/art:5, loi:90-11/art:7 | ok | ok | loi:90-11/art:7 |
| Q05 | fr | loi:90-11/art:12, loi:90-11/art:12 bis | ok | ok | loi:90-11/art:12, loi:90-11/art:12 bis |
| Q06 | fr | loi:90-11/art:6, loi:90-11/art:7 | ok | ok | loi:90-11/art:6, loi:90-11/art:7 |
| Q07 | fr | loi:90-11/art:12 | ok | ok | — |
| Q08 | fr | loi:90-11/art:12 | ok | ok | loi:90-11/art:12 |
| Q09 | fr | loi:90-11/art:73-2, loi:90-11/art:73-3, loi:90-11/art:73-4 | ok | ok | loi:90-11/art:73-4 |
| Q10 | fr | — | ok | ok | — |
| Q11 | fr | loi:90-11/art:39, loi:90-11/art:40, loi:90-11/art:41 | ok | ok | loi:90-11/art:39, loi:90-11/art:40 |
| Q12 | fr | loi:90-11/art:120, loi:90-11/art:68 | ok | ok | loi:90-11/art:120, loi:90-11/art:68 |
| Q13 | ar | loi:90-11/art:22 | ok | ok | — |
| Q14 | ar | loi:90-11/art:31 | ok | ok | loi:90-11/art:31 |
| Q15 | ar | loi:90-11/art:32 | ok | ok | loi:90-11/art:32 |
| Q16 | ar | loi:90-11/art:39 | ok | ok | loi:90-11/art:39 |
| Q17 | ar | loi:90-11/art:84 | ok | ok | loi:90-11/art:84 |
| Q18 | fr | — | ok | ok | — |
| Q19 | fr | — | ok | ok | — |
| Q20 | fr | — | ok | ok | — |
| Q21 | fr | loi:90-11/art:12 | ok | ok | loi:90-11/art:12 |
| Q22 | ar | loi:90-11/art:12, loi:90-11/art:14 | ok | ok | loi:90-11/art:12, loi:90-11/art:14 |
| Q23 | fr | loi:90-11/art:87, loi:90-11/art:87 bis | ok | ok | loi:90-11/art:87 bis |
| Q24 | ar | loi:90-11/art:67, loi:90-11/art:68 | ok | ok | loi:90-11/art:67, loi:90-11/art:68 |
| Q25 | ar | loi:90-11/art:22 | ok | ok | loi:90-11/art:22 |
| Q26 | fr | loi:90-11/art:101 | ok | ok | loi:90-11/art:101 |
| Q27 | fr | loi:90-11/art:18 | ok | ok | loi:90-11/art:18 |
| Q28 | fr | loi:90-11/art:87 bis | ok | ok | — |
| Q29 | fr | loi:90-11/art:106 | ok | ok | loi:90-11/art:106 |
| Q30 | fr | loi:90-11/art:124 | ok | ok | loi:90-11/art:124 |
| Q31 | fr | loi:90-11/art:22, loi:90-11/art:31 | ok | ok | loi:90-11/art:31 |
| Q32 | fr | loi:90-11/art:41, loi:90-11/art:43 | ok | ok | loi:90-11/art:41, loi:90-11/art:43 |

## Limites d’interprétation

- Le statut `ok` confirme l’exécution technique d’une réponse, pas sa justesse juridique.
- Les métriques de citations mesurent la correspondance avec les références attendues ; elles ne constituent pas une note globale de justesse des réponses.
- Le contrôle automatique des versions datees est de 4/5 ; la vérification manuelle de Q31 est documentée dans `docs/protocole_evaluation_32.md`.
- Le LLM seul reçoit la question sans document du corpus.

Le fichier JSON associé contient les sorties détaillées des 32 questions et les traces d’exécution.
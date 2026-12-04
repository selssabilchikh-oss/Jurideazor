# Audit de justesse du graphe

## 1. Objectif

Verifier manuellement un echantillon de 20 relations extraites de `data/graph/graphe.json`, sans modifier le graphe ni les fichiers d'extraction.

Echantillon genere avec la seed 2026 :
- 10 relations `modifie` / `abroge`
- 10 relations `renvoie_a`

## 2. Relations modifie / abroge

### Relations confirmees (10/10)

| Source | Cible | Relation | Preuve |
|---|---|---|---|
| ord:96-21 | art:54 | modifie | Confirmee - Art. 8 de l'ordonnance 96-21 |
| ord:96-21 | art:73-4 | modifie | Confirmee - Art. 9 |
| ord:96-21 | art:114 | modifie | Confirmee - Art. 17 |
| ord:96-21 | art:119 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| ord:96-21 | art:127 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| ord:96-21 | art:129 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| ord:96-21 | art:132 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| ord:96-21 | art:133 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| lf:2015/art:89 | loi:90-11/art:87 | modifie | Confirmee - `articles_sources.json`, JO n° 78 du 31 decembre 2014 |
| ord:97-03 | loi:90-11/art:24 | abroge | Confirmee - Art. 8, JO n° 03 du 12 janvier 1997 |

Pour les articles 119, 127, 129, 132 et 133, la modification verifiee correspond notamment a l'ajout de l'expression « accord collectif » apres « convention collective », et non necessairement a une reformulation integrale.

La relation issue de l'article 89 de la loi de finances pour 2015 est explicite : l'article 87 de la loi 90-11 est modifie et redige comme suit.

L'article 8 de l'ordonnance 97-03 abroge explicitement les articles 22 a 26 de la loi 90-11, ce qui confirme la relation vers l'article 24.

### Observation supplementaire hors echantillon

L'article 90 de la loi de finances pour 2015 abroge les dispositions de l'article 87 bis de la loi 90-11. Cette relation est mentionnee dans `articles_sources.json`, mais elle ne fait pas partie des 20 relations de l'echantillon audite.

## 3. Relations renvoie_a

Source examinee :
`data/processed/loi_90_11.txt`

### Relations confirmees (10/10)

| Source | Cible | Type de reference | Verdict |
|---|---|---|---|
| art:96 | art:94 | Reference explicite aux alineas 1 et 3 | Correcte |
| art:12 bis | art:12 | Reference explicite | Correcte |
| art:145 | art:51 | Reference par intervalle 38-52 | Correcte |
| art:73-2 | art:73 | Reference explicite | Correcte |
| art:79 | art:75 | Reference explicite | Correcte |
| art:98 | art:97 | Reference explicite, cite deux fois | Correcte |
| art:73-4 | art:73 | Reference explicite | Correcte |
| art:145 | art:40 | Reference par intervalle 38-52 | Correcte |
| art:157 | art:3 | Reference explicite avec reserve juridique | Correcte |
| art:145 | art:43 | Reference par intervalle 38-52 | Correcte |

### Observations

- Art. 145 renvoie aux articles 38 a 52 : les relations vers 40, 43 et 51 sont donc validees par une reference collective couvrant cet intervalle.
- Art. 157 contient « sous reserve des dispositions de l'article 3 ci-dessus » : la relation vers l'article 3 est explicite.
- Les autres references verifiees sont directement mentionnees dans le texte des articles sources.

## 4. Bilan de l'echantillon

| Type de relation | Echantillon | Confirme | Non confirme |
|---|---:|---:|---:|
| modifie / abroge | 10 | 10 | 0 |
| renvoie_a | 10 | 10 | 0 |
| Total | 20 | 20 | 0 |

Taux de confirmation sur cet echantillon : 100 % (20 relations confirmees sur 20).

Aucune relation incorrecte n'a ete detectee dans l'echantillon examine.

Ce resultat constitue un audit sur un echantillon limite de 20 relations. Il ne represente pas une mesure de precision globale du graphe.

## 5. Limites

- Echantillon limite a 20 relations.
- Verification manuelle basee sur les fichiers textuels/OCR et les sources juridiques disponibles localement.
- Certaines modifications sont confirmees par OCR et doivent etre interpretees selon leur portee exacte.
- La relation relative a l'article 87 bis est une observation supplementaire hors echantillon.
- Aucun changement n'a ete apporte au graphe durant cette verification.
- Cas de l'article 22 de la loi 90-11 : `est_abroge()` s'appuie actuellement sur la date de la relation du graphe (11/01/1997, date de signature de l'ordonnance 97-03). Or, l'article 9 de cette ordonnance reporte son entrée en vigueur de deux mois après sa publication au JO du 12/01/1997, soit le 12/03/1997. La fonction peut donc considérer l'article comme abrogé avant sa date effective d'abrogation. Cette limite est identifiée et la correction de la logique est reportée à la semaine 5. Le graphe n'est pas modifié dans le cadre de cette correction.

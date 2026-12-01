# Audit preliminaire de justesse du graphe

## 1. Objectif

Verifier manuellement un echantillon de 20 relations extraites de `data/graph/graphe.json`, sans modifier le graphe ni les fichiers d'extraction.

Echantillon genere avec la seed 2026 :
- 10 relations `modifie` / `abroge`
- 10 relations `renvoie_a`

## 2. Relations modifie / abroge

Source principale examinee :
`data/processed/ocr/ordonnance_96_21_ocr_v2.txt`

### Relations confirmees (8/10)

| Source | Cible | Relation | Verdict |
|---|---|---|---|
| ord:96-21 | art:54 | modifie | Confirmee - Art. 8 |
| ord:96-21 | art:73-4 | modifie | Confirmee - Art. 9 |
| ord:96-21 | art:114 | modifie | Confirmee - Art. 17 |
| ord:96-21 | art:119 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| ord:96-21 | art:127 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| ord:96-21 | art:129 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| ord:96-21 | art:132 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |
| ord:96-21 | art:133 | modifie | Confirmee - Art. 18, ajout de « accord collectif » |

Pour les articles 119, 127, 129, 132 et 133, la modification verifiee correspond notamment a l'ajout de l'expression « accord collectif » apres « convention collective », et non necessairement a une reformulation integrale.

### Relations non verifiees (2/10)

| Source | Cible | Relation | Statut |
|---|---|---|---|
| lf:2015/art:89 | loi:90-11/art:87 | modifie | Non verifiee |
| ord:97-03 | loi:90-11/art:24 | abroge | Non verifiee |

Ces relations ne sont pas classees comme fausses : les preuves primaires n'ont pas ete confirmees lors de cet audit.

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

| Type de relation | Echantillon | Confirme | Non verifie |
|---|---:|---:|---:|
| modifie / abroge | 10 | 8 | 2 |
| renvoie_a | 10 | 10 | 0 |
| Total | 20 | 18 | 2 |

Aucune relation incorrecte n'a ete detectee parmi les relations confirmees.

Ce resultat constitue un audit preliminaire sur un echantillon de 20 relations. Il ne represente pas une mesure de precision globale du graphe. Les deux relations non verifiees necessitent une consultation de leurs textes juridiques sources.

## 5. Limites

- Echantillon limite a 20 relations.
- Verification manuelle basee sur les fichiers textuels/OCR disponibles localement.
- Certaines modifications sont confirmees par OCR et doivent etre interpretees selon leur portee exacte.
- Deux relations `modifie` / `abroge` restent a confirmer.
- Aucun changement n'a ete apporte au graphe durant cette verification.

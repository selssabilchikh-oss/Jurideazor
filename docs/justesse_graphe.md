# Audit de justesse du graphe

## 1. Objectif et méthodologie

Vérifier manuellement un échantillon de 20 relations tirées de `data/graph/graphe.json`, afin d'évaluer leur conformité aux textes juridiques sources.

L'échantillon a été généré avec la seed `2026` :
- 10 relations `modifie` / `abroge`.
- 10 relations `renvoie_a`.

L'origine des relations est déterminée à partir des fichiers sources et du processus de construction du graphe :
- `relations.json` : relations juridiques présentes dans un fichier JSON ajouté comme données et contrôlées par `verifier_relations.py` ; origine classée comme **saisie à la main**.
- `relations_entites.json` : relations `renvoie_a` générées automatiquement par `extraire_entites.py` à partir du contenu des articles ; origine **extraite par script**.

## 2. Tableau des 20 relations vérifiées

| Relation | Texte source | Origine | Correcte |
|---|---|---|---|
| ord:96-21 → art:54 (`modifie`) | Ordonnance 96-21, art. 8 | Saisie à la main | Oui |
| ord:96-21 → art:73-4 (`modifie`) | Ordonnance 96-21, art. 9 | Saisie à la main | Oui |
| ord:96-21 → art:114 (`modifie`) | Ordonnance 96-21, art. 17 | Saisie à la main | Oui |
| ord:96-21 → art:119 (`modifie`) | Ordonnance 96-21, art. 18 : ajout de « accord collectif » | Saisie à la main | Oui |
| ord:96-21 → art:127 (`modifie`) | Ordonnance 96-21, art. 18 : ajout de « accord collectif » | Saisie à la main | Oui |
| ord:96-21 → art:129 (`modifie`) | Ordonnance 96-21, art. 18 : ajout de « accord collectif » | Saisie à la main | Oui |
| ord:96-21 → art:132 (`modifie`) | Ordonnance 96-21, art. 18 : ajout de « accord collectif » | Saisie à la main | Oui |
| ord:96-21 → art:133 (`modifie`) | Ordonnance 96-21, art. 18 : ajout de « accord collectif » | Saisie à la main | Oui |
| lf:2015/art:89 → loi:90-11/art:87 (`modifie`) | Loi de finances pour 2015, art. 89 ; JO n° 78 du 31 décembre 2014 | Saisie à la main | Oui |
| ord:97-03 → loi:90-11/art:24 (`abroge`) | Ordonnance 97-03, art. 8 ; JO n° 03 du 12 janvier 1997 | Saisie à la main | Oui |
| art:96 → art:94 (`renvoie_a`) | Loi 90-11, art. 96 : référence explicite aux alinéas 1 et 3 de l'art. 94 | Extraite par script | Oui |
| art:12 bis → art:12 (`renvoie_a`) | Loi 90-11, art. 12 bis : référence explicite à l'art. 12 | Extraite par script | Oui |
| art:145 → art:51 (`renvoie_a`) | Loi 90-11, art. 145 : référence aux articles 38 à 52 | Extraite par script | Oui |
| art:73-2 → art:73 (`renvoie_a`) | Loi 90-11, art. 73-2 : référence explicite à l'art. 73 | Extraite par script | Oui |
| art:79 → art:75 (`renvoie_a`) | Loi 90-11, art. 79 : référence explicite à l'art. 75 | Extraite par script | Oui |
| art:98 → art:97 (`renvoie_a`) | Loi 90-11, art. 98 : référence explicite à l'art. 97, citée deux fois | Extraite par script | Oui |
| art:73-4 → art:73 (`renvoie_a`) | Loi 90-11, art. 73-4 : référence explicite à l'art. 73 | Extraite par script | Oui |
| art:145 → art:40 (`renvoie_a`) | Loi 90-11, art. 145 : référence aux articles 38 à 52 | Extraite par script | Oui |
| art:157 → art:3 (`renvoie_a`) | Loi 90-11, art. 157 : « sous réserve des dispositions de l'article 3 ci-dessus » | Extraite par script | Oui |
| art:145 → art:43 (`renvoie_a`) | Loi 90-11, art. 145 : référence aux articles 38 à 52 | Extraite par script | Oui |

### Précisions sur les vérifications

Pour les articles 119, 127, 129, 132 et 133, la modification vérifiée correspond notamment à l'ajout de l'expression « accord collectif » après « convention collective », et non nécessairement à une reformulation intégrale.

La relation issue de l'article 89 de la loi de finances pour 2015 est explicite : l'article 87 de la loi 90-11 est modifié et rédigé comme suit.

L'article 8 de l'ordonnance 97-03 abroge explicitement les articles 22 à 26 de la loi 90-11, ce qui confirme la relation vers l'article 24.

Pour les relations `renvoie_a`, le texte examiné est `data/processed/loi_90_11.txt`. L'article 145 renvoie aux articles 38 à 52 ; les relations vers les articles 40, 43 et 51 sont donc validées par cette référence collective. L'article 157 contient la formule « sous réserve des dispositions de l'article 3 ci-dessus », ce qui confirme explicitement la relation vers l'article 3.

## 3. Taux de justesse par origine

| Origine | Relations vérifiées | Correctes | Incorrectes | Taux de justesse |
|---|---:|---:|---:|---:|
| Saisie à la main | 10 | 10 | 0 | 100 % |
| Extraite par script | 10 | 10 | 0 | 100 % |
| **Total** | **20** | **20** | **0** | **100 %** |

Le taux global de justesse sur l'échantillon est de **100 % (20 relations correctes sur 20)**.

Aucune relation incorrecte n'a été détectée dans l'échantillon examiné.

Ce résultat concerne uniquement l'échantillon sélectionné et ne constitue pas une mesure de précision globale de l'ensemble du graphe.

## 4. Observation supplémentaire hors échantillon

L'article 90 de la loi de finances pour 2015 abroge les dispositions de l'article 87 bis de la loi 90-11. Cette relation est mentionnée dans `articles_sources.json`, mais elle ne fait pas partie des 20 relations de l'échantillon audité.

## 5. Limites et correction temporelle

- Échantillon limité à 20 relations.
- Vérification manuelle basée sur les fichiers textuels/OCR et les sources juridiques disponibles localement.
- Certaines modifications sont confirmées par OCR et doivent être interprétées selon leur portée exacte.
- La relation relative à l'article 87 bis est une observation supplémentaire hors échantillon.
- Aucun changement n'a été apporté au graphe durant cette vérification.

### Cas de l'article 22 de la loi 90-11

L'article 9 de l'ordonnance 97-03 reporte son entrée en vigueur de deux mois après sa publication au JO du 12/01/1997, soit le 12/03/1997.

La fonction `est_abroge()` utilisait auparavant la date de la relation du graphe (11/01/1997, date de signature de l'ordonnance), ce qui pouvait considérer l'article 22 comme abrogé avant la date effective.

Cette logique a été corrigée dans le travail de la semaine 5 : `est_abroge()` utilise désormais la date d'entrée en vigueur issue de `versions.json`. Les tests vérifient notamment que l'article 22 n'est pas considéré comme abrogé au 01/02/1997, mais l'est au 01/04/1997.

Correction réalisée dans le commit `d7be64d` (`fix: use effective repeal dates in est_abroge`), sur la branche `fix/est-abroge-date-entree-vigueur`.
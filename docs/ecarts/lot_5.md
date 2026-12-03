# Écarts arabe / français — lot 5 (art. 106 à 131) — Hadil

## Objectif

Comparer les deux éditions du **Journal officiel n° 17 du 25 avril 1990**, en arabe et en français, afin de vérifier la concordance des données numériques des articles 106 à 131.

**Sources officielles :**
- Édition arabe : https://www.joradp.dz/FTP/jo-arabe/1990/A1990017.pdf
- Édition française : https://www.joradp.dz/FTP/jo-francais/1990/F1990017.pdf

La comparaison a été réalisée à partir du résultat de `python src/parse/comparer_nombres.py`, puis complétée par une vérification manuelle des deux PDF officiels.

## Méthode de vérification

Pour chaque article vérifié :

1. Comparer les nombres présents dans les deux versions originales de 1990 : délais, durées, taux, montants et autres quantités.
2. Reporter dans les colonnes « Nombre AR » et « Nombre FR » les valeurs réellement lues dans les PDF.
3. Indiquer les numéros de page imprimés sur le Journal officiel, et non les numéros des pages PDF.
4. Indiquer « Oui » dans la colonne « Écart numérique » lorsqu'une différence est constatée entre les deux éditions, sinon « Non ».
5. En cas d'écart, reproduire les phrases exactes en arabe et en français contenant le nombre concerné.

**Précautions :**
- Les résultats automatiques servent uniquement d'indication pour orienter la vérification. Le script peut mal interpréter certains nombres écrits en lettres, notamment les nombres composés comme « vingt-quatre » ou « التاسعة ». Une vérification manuelle reste donc nécessaire.
- La colonne « Nombres WIPO 1997 » correspond à un texte français intégrant des modifications postérieures à 1990. Pour les articles modifiés après 1990, seule l'édition française originale du JO de 1990 est utilisée pour cette comparaison.
- Les numéros d'articles cités à l'intérieur des dispositions ne sont pas considérés comme des quantités normatives supplémentaires.

## Résultats de la comparaison manuelle

Les nombres présentés ci-dessous ont été vérifiés dans les deux PDF officiels du JO n° 17 du 25 avril 1990. Les pages indiquées correspondent aux numéros imprimés sur le Journal officiel.

| Art. | Nombre AR (édition 1990) | Nombre FR (édition 1990) | Page AR | Page FR | Écart numérique | Observation |
|---|---|---|---:|---:|---|---|
| 106 | 10 heures par mois | 10 heures par mois | 572 | 497 | Non | Crédit d'heures mensuel des délégués du personnel |
| 120 | 14 éléments, numérotés de 1 à 14 | 14 éléments, numérotés de 1 à 14 | 573 | 498 | Non | Liste des matières pouvant être traitées par les conventions collectives |
| 124 | 3 à 7 membres ; maximum de 11 membres | 3 à 7 membres ; maximum de 11 membres | 573 | 498 | Non | Représentation des parties dans les conventions d'entreprise et de rang supérieur |
| 131 | 12 mois | 12 mois | 574 | 499 | Non | Délai pendant lequel la dénonciation ne peut intervenir après l'enregistrement |

### Bilan

Aucun écart numérique n'a été constaté entre les deux éditions originales de 1990 pour les articles 106, 120, 124 et 131.

## Précisions de vérification

- **Article 124 :** cet article a été ajouté à la vérification manuelle, car il ne figurait pas dans la sélection automatique initiale. Il prévoit une représentation de trois à sept membres par partie pour les conventions d'entreprise et un maximum de onze membres par partie pour les conventions de rang supérieur.
- **Article 120 :** le point 7 de la version arabe indique « تحديد النفقات المهنية », correspondant au remboursement des frais dans la version française. La liste comporte quatorze éléments dans les deux éditions.
- **Article 131 :** le délai indiqué est de douze mois dans les deux éditions de 1990. La mention d'une modification postérieure dans les métadonnées ne remplace pas la comparaison des deux PDF originaux.
- **Numérotation des dispositions :** les références à d'autres articles présentes dans le texte ne sont pas comptabilisées comme des quantités normatives supplémentaires.

## Sources consultées

- Journal officiel n° 17/1990, édition arabe, pages imprimées 572 à 574.
- Journal officiel n° 17/1990, édition française, pages imprimées 497 à 499.

**Vérification et comparaison : Hadil.**

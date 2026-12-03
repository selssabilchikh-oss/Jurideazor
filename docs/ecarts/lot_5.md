
# Écarts arabe / français — lot 5 (art. 106 à 131) — Hadil

Comparaison des deux éditions du **même JO n° 17 du 25/04/1990** :
- arabe : https://www.joradp.dz/FTP/jo-arabe/1990/A1990017.pdf
- français : https://www.joradp.dz/FTP/jo-francais/1990/F1990017.pdf

Généré par `python src/parse/comparer_nombres.py`, puis **complété à la main**.

## Comment remplir

Pour chaque article du tableau :
1. Ouvre l'article dans les deux PDF et compare **chaque nombre** (délai, durée, taux, montant, âge).
2. Colonnes « Nombre AR » et « Nombre FR » : les nombres lus dans les PDF (pas dans le tableau automatique).
3. Colonnes « Page AR » et « Page FR » : le numéro de page **imprimé sur le journal** (ex. 490), pas celui du PDF.
4. « Écart » : `oui` si un nombre diffère entre les deux éditions de 1990, sinon `non`.
5. Si oui, recopie dans « Texte arabe » et « Texte français » la phrase exacte qui contient le nombre.

⚠️ Les trois premières colonnes sont seulement un **indice** pour trier : le script lit mal les nombres en lettres composés (« vingt-quatre », « التاسعة »). **Vérifie tous les articles du tableau**, même avec « non ».

⚠️ La colonne « Nombres WIPO 1997 » vient du texte français de WIPO, qui intègre les modifications jusqu'en 1997. Pour un article marqué « Modifié après 1990 », une différence peut venir de la modification : seul le PDF français de 1990 fait foi pour la comparaison.

## Résultats de la comparaison manuelle

Les nombres ci-dessous ont été vérifiés dans les deux PDF officiels du JO n° 17 du 25 avril 1990. Les pages indiquées sont les numéros imprimés sur le journal.

| Art. | Nombre AR (édition 1990) | Nombre FR (édition 1990) | Page AR | Page FR | Écart numérique | Observation |
|---|---|---|---:|---:|---|---|
| 106 | 10 heures par mois | 10 heures par mois | 572 | 497 | Non | Crédit d'heures mensuel des délégués du personnel |
| 120 | 14 éléments, numérotés de 1 à 14 | 14 éléments, numérotés de 1 à 14 | 573 | 498 | Non | Liste des matières pouvant être traitées par les conventions collectives |
| 124 | 3 à 7 membres ; maximum de 11 membres | 3 à 7 membres ; maximum de 11 membres | 573 | 498 | Non | Représentation des parties dans les conventions d'entreprise et de rang supérieur |
| 131 | 12 mois | 12 mois | 574 | 499 | Non | Délai pendant lequel la dénonciation ne peut intervenir après l'enregistrement |

**Bilan :** aucun écart numérique n'a été constaté entre les deux éditions de 1990 pour les articles 106, 120, 124 et 131.

### Précisions de vérification

- L'article 124 a été ajouté à la vérification manuelle : il ne figurait pas dans la sélection automatique initiale. Il indique bien une représentation de trois à sept membres par partie pour les conventions d'entreprise et un maximum de onze membres par partie pour les conventions de rang supérieur.
- Pour l'article 120, le point 7 de la version arabe indique « تحديد النفقات المهنية », correspondant au remboursement des frais dans la version française. La liste comporte quatorze éléments dans les deux éditions.
- L'article 131 mentionne douze mois dans les deux éditions de 1990. La mention d'une modification postérieure dans les métadonnées ne remplace pas la comparaison entre les deux PDF originaux de 1990.
- Les numéros d'articles cités à l'intérieur des dispositions ne sont pas comptés comme des quantités normatives supplémentaires.

### Sources consultées

- Édition arabe, JO n° 17/1990, pages imprimées 572 à 574 (pages PDF correspondantes vérifiées).
- Édition française, JO n° 17/1990, pages imprimées 497 à 499 (pages PDF correspondantes vérifiées).

Relu et comparé : Hadil.

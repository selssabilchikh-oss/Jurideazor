# Écarts arabe / français — lot 2 (art. 27 à 53) — Rihab

Comparaison des deux éditions du **même JO n° 17 du 25/04/1990** :

- Arabe : https://www.joradp.dz/FTP/jo-arabe/1990/A1990017.pdf
- Français : https://www.joradp.dz/FTP/jo-francais/1990/F1990017.pdf

Généré par `python src/parse/comparer_nombres.py`, puis **complété à la main** après vérification des deux éditions.

## Comment remplir

Pour chaque article du tableau :

1. Ouvrir l'article dans les deux PDF et comparer chaque nombre (délai, durée, taux, montant, âge).
2. Colonnes « Nombre AR » et « Nombre FR » : les nombres relevés dans les PDF.
3. Colonnes « Page AR » et « Page FR » : le numéro de page imprimé sur le journal, et non celui du PDF.
4. « Écart » : `oui` si un nombre diffère entre les deux éditions de 1990, sinon `non`.
5. En cas d'écart, recopier dans « Texte arabe » et « Texte français » la phrase exacte contenant le nombre.

⚠️ Les trois premières colonnes sont seulement un indice pour trier : le script peut mal lire les nombres écrits en lettres. Les articles doivent être vérifiés manuellement, même lorsque l'indice automatique indique « non ».

⚠️ La colonne « Nombres WIPO 1997 » vient du texte français de WIPO, qui intègre les modifications jusqu'en 1997. Pour un article marqué « Modifié après 1990 », une différence avec WIPO peut provenir d'une modification postérieure. Seules les deux éditions de 1990 servent à cette comparaison.

## Articles vérifiés

| Art. | Nombres arabe (relu) | Nombres WIPO 1997 | Indice automatique | Modifié après 1990 | Nombre AR | Nombre FR | Page AR | Page FR | Écart | Texte arabe | Texte français |
|---|---|---|---|---|---|---|---:|---:|---|---|---|
| 27 | — | 5, 21 | **oui** | non | 21, 5 | 21, 5 | 565 | 490 | non | — | — |
| 28 | 19 | 19 | non | non | 19 | 19 | 565 | 490 | non | — | — |
| 31 | 20 | 20 | non | modifié en 1996 (ord. 96-21) | 20 % | 20 % | 565 | 491 | non | — | — |
| 32 | 50 | 50 | non | non | 50 % | 50 % | 565 | 491 | non | — | — |
| 40 | 30 | 1, 30 | **oui** | non | 1er juillet, 30 juin | 1er juillet, 30 juin | 566 | 491 | non | — | — |
| 41 | 2, 30 | 2, 30 | non | non | 2,5 jours | 2,5 jours | 566 | 491 | non | — | — |
| 42 | 10 | 10 | non | modifié en 1996 (ord. 96-21) | 10 jours | 10 jours | 566 | 491 | non | — | — |
| 43 | 4, 4, 24, 180 | 4, 4, 4, 20, 20, 100 | **oui** | non | 24 jours, 4 semaines, 180 heures | 24 jours, 4 semaines, 180 heures | 566 | 491 | non | — | — |
| 44 | 5, 15 | 1, 15 | **oui** | modifié en 1996 (ord. 96-21) | 15 jours ouvrables | 15 jours ouvrables | 566 | 491 | non | — | — |
| 52 | 10 | — | **oui** | non | 1/12 | 1/12 | 567 | 492 | non | — | — |

**10 articles vérifiés.**

**Résultat :** aucun écart numérique constaté entre les deux éditions de 1990 pour les articles examinés.

**Relu par :** Rihab Draoui

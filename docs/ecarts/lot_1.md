# Écarts arabe / français — lot 1 (art. 1 à 26) — Selssabil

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

## Articles à vérifier

| Art. | Nombres arabe (relu) | Nombres WIPO 1997 | Indice automatique | Modifié après 1990 | Nombre AR | Nombre FR | Page AR | Page FR | Écart | Texte arabe | Texte français |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 | 16 | — | **oui** | non |  |  |  |  |  |  |  |
| 18 | 6, 12 | 10, 12 | **oui** | non |  |  |  |  |  |  |  |
| 22 | 5, 44 | 5, 40, 44 | **oui** | abroge 1997 (ord:97-03) |  |  |  |  |  |  |  |
| 24 | 2000 | 2000 | non | abroge 1997 (ord:97-03) |  |  |  |  |  |  |  |
| 26 | 10, 12 | 12 | **oui** | abroge 1997 (ord:97-03) |  |  |  |  |  |  |  |

5 articles à vérifier.

Relu par : 

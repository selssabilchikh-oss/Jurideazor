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
| 15 | 16 | — | **oui** | non | 16 (« ست عشرة (16) سنة ») | 16 (« seize ans », en lettres) | 564 | 490 | non |  |  |
| 18 | 6, 12 | 10, 12 | **oui** | non | 6 ; 12 | 10 ; 12 | 564 | 490 | oui | « لمدة تجريبية لاتتعدى ستة (06) اشهر، كما يمكن ان ترفع هذه المدة الى اثني عشر (12) شهرا لمناصب العمل ذات التأهيل العالي » | « une période d'essai dont la durée ne peut excéder dix (10) mois. Cette période peut être portée à douze (12) mois pour les postes de travail de haute qualification » |
| 22 | 5, 44 | 5, 40, 44 | **oui** | abroge 1997 (ord:97-03) | 44 (« أربع وأربعون (44) ساعة ») ; 5 (« خمسة أيام ») | 44 (« quarante quatre (44) heures ») ; 5 (« cinq (5) jours ») | 565 | 490 | non |  |  |
| 24 | 2000 | 2000 | non | abroge 1997 (ord:97-03) | 2000 (« ألفا (2000) ساعة في السنة ») | 2000 (« 2000 heures par année ») | 565 | 490 | non |  |  |
| 25 | — | — | non | abroge 1997 (ord:97-03) | 1 heure, ½ heure (« ساعة واحدة »، « نصفها ») | 1 heure, ½ heure (« une heure dont une demi-heure ») | 565 | 490 | non |  |  |
| 26 | 10, 12 | 12 | **oui** | abroge 1997 (ord:97-03) | 12 (« اثني عشرة ساعة (12) في اليوم ») | 12 (« douze heures », en lettres) | 565 | 490 | non |  |  |

6 articles vérifiés (5 listés par le script + l'art. 25, ajouté car il contient une durée écrite en lettres).

## Notes de vérification

- Pages lues sur l'image des deux PDF : arabe pp. 562 à 565, français pp. 488 à 490.
- Art. 1 à 12, 14, 16, 17, 19 à 21 : aucun délai, durée, taux ni montant dans les deux éditions.
- Art. 13 : « نصف المدة القانونية » / « la moitié de la durée légale » : même règle, sans nombre.
- Art. 18 : seul écart du lot. L'édition arabe (originale) dit six (6) mois, l'édition française du même JO dit dix (10) mois ; la durée pour la haute qualification est la même (12 mois). Aucun texte modificatif ne vise l'art. 18 : écart constaté entre les deux éditions de 1990.
- Art. 22 : la valeur 40 de la colonne WIPO vient de l'ordonnance 97-03 (après 1990) ; en 1990, les deux éditions disent 44 heures.
- Observation hors lot (pour le lot 6, art. 157) : dans les visas de la loi, l'édition française cite « l'ordonnance n° 71-74 du 16 novembre 1971 » (p. 488), comme l'édition arabe. Le « 8 novembre » de l'art. 157 en français est donc une incohérence interne à l'édition française.

Relu par : Selssabil
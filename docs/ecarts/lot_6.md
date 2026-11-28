# Écarts arabe / français — lot 6 (art. 132 à 158) — Oum Keltoum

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
| 133 | 30 | 30 | non | modifie 1996 (ord:96-21) | 30 | 30 | 574 | 499 | non |  |  |
| 139 | 12 | 12 | non | non | 12 | 12 | 574 | 499 | non |  |  |
| 140 | 2, 15, 1000, 2000 | 2, 15, 1000, 2000 | non | non | 2, 15, 1000, 2000 | 2, 15, 1000, 2000 | 574 | 499 | non |  |  |
| 141 | 2000, 4000 | 2000, 4000 | non | non | 2000, 4000 | 2000, 4000 | 574 | 500 | non |  |  |
| 142 | 3, 3, 2000, 2000, 5000, 10000 | 2, 3, 2000, 2000, 5000, 10000 | **oui** | non | 3, 3, 2000, 2000, 5000, 10000 | 3, 3, 2000, 2000, 5000, 10000 | 574 | 500 | non |  |  |
| 143 | 500, 1000 | 500, 1000 | non | non | 500, 1000 | 500, 1000 | 575 | 500 | non |  |  |
| 144 | 1000, 2000 | 1000, 2000 | non | non | 1000, 2000 | 1000, 2000 | 575 | 500 | non |  |  |
| 145 | 1000, 2000 | 1000, 2000 | **oui** | non | 1000, 2000 | 1000, 2000 | 575 | 500 | non |  |  |
| 146 | 2000, 5000 | 2000, 5000 | non | non | 2000, 5000 | 2000, 5000 | 575 | 500 | non |  |  |
| 147 | 1000, 2000 | 1000, 2000 | non | non | 1000, 2000 | 1000, 2000 | 575 | 500 | non |  |  |
| 148 | 500, 1000 | 500, 1000 | non | non | 500, 1000 | 500, 1000 | 575 | 500 | non |  |  |
| 149 | 1000, 2000, 2000, 5000 | 1000, 2000, 2000, 5000 | non | non | 1000, 2000, 2000, 5000 | 1000, 2000, 2000, 5000 | 575 | 500 | non |  |  |
| 150 | 3, 1000, 2000, 2000, 4000 | 1, 2, 3, 1000, 2000, 2000, 4000 | **oui** | non | 2 ,3, 1000, 2000, 2000, 4000 | 1, 2, 3, 1000, 2000, 2000, 4000 | 575 | 500 | oui | يعاقب بغرامة مالية تتراوح من 1000 دج إلى 2000 دج على كل مخالفة لوجوب دفع المرتب عند حلول أجل استحقاقه، وتتضاعف العقوبة حسب عدد المخالفات.
وفي حالة العود، تتراوح الغرامة من 2000 دج إلى 4000 دج، وتطبق حسب عدد المخالفات وبالحبس من ثلاثة (3) أشهر أو بإحدى هاتين العقوبتين فقط. | Toute infraction à l’obligation de versement à terme échu de la rémunération due est punie d’une amende de 1.000 à 2.000 DA, multipliée par autant de fois qu’il y a d’infractions.
En cas de récidive, la peine est de 2.000 à 4.000 DA applicable autant de fois qu’il y a d’infractions et d’un emprisonnement d’un (1) mois à trois (3) mois, ou de l’une de ces deux (2) peines seulement. |
| 151 | 3, 5000, 20000 | 1, 2, 3, 5000, 20000 | **oui** | non | 1, 2, 3, 5000, 20000 | 1, 2, 3, 5000, 20000 | 575 | 500 | non |  |  |
| 152 | 1000, 4000 | 1000, 4000 | non | non | 1000, 4000 | 1000, 4000 | 575 | 500 | non |  |  |
| 154 | 2000, 4000, 4000, 8000 | 1, 2000, 4000, 4000, 8000 | **oui** | non | 2000, 4000, 4000, 8000 | 2000, 4000, 4000, 8000 | 575 | 500 | non |  |  |
| 157 | 1, 3, 5, 6, 8, 12, 16, 21, 27, 27, 29, 31, 71, 179, 199, 216, 1971, 1975, 1978, 1981, 1981, 1982 | 3, 5, 6, 8, 8, 12, 21, 27, 27, 29, 31, 74, 1971, 1975, 1978, 1981, 1981, 1982 | oui | non | 1, 3, 5, 6, 8, 12, 16, 21, 27, 27, 29, 31, 71, 74, 75, 78, 81, 81, 82, 179, 199, 216, 1971, 1975, 1978, 1981, 1981, 1982 | 1, 3, 5, 6, 8, 8, 12, 21, 27, 27, 29, 31, 71, 74, 75, 78, 81, 81, 82, 179, 199, 216, 1971, 1975, 1978, 1981, 1981, 1982 | 576 | 501 | oui | الأمر رقم 71-74 المؤرخ في 16 نوفمبر 1971 | l’ordonnance n° 71-74 du 8 novembre 1971 relative à la gestion socialiste des entreprises. | 
| 158 | 21, 26, 1410, 1990 | — | oui | non | 21, 26, 1410, 1990 | 21, 1990 | 576 | 501 | oui | حرر بالجزائر في 26 رمضان عام 1410 الموافق 21 أبريل سنة 1990. | Fait à Alger, le 21 avril 1990. |

18 articles à vérifier.

Relu par : Oum Keltoum
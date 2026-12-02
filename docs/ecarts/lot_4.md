# Écarts arabe / français — lot 4 (art. 80 à 105) — Ikram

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
| 93 | 91, 92, 99 | — | **oui** | modifie 1996 (ord:96-21) | 91, 92, 99 | 91, 92, 99 | 570 | 495 | non |  |  |
| 94 | 1, 2, 3, 3, 4, 5, 5, 6, 7, 15 | 1, 2, 3, 4, 5, 6, 7, 15 | **oui** | non | 1, 2, 3, 4, 5, 6, 7 (alinéas) ; 3 mois (« ثلاثة أشهر ») ; 15 | 1, 2, 3, 4, 5, 6, 7 (alinéas) ; « trimestre » (= 3 mois) ; 15 | 570-571 | 495-496 | non |  |  |
| 97 | 21, 91, 92 | 20, 21 | **oui** | modifie 1996 (ord:96-21) | 91, 92 ; 21 ; « سنة » (= 1 an, en lettres) ; « الدرجة الاولى » (= 1er degré) | 91, 92 ; 21 ; « une année » (= 1 an) ; « premier degré » | 571 | 496 | non |  |  |
| 98 | — | 2, 2, 30 | **oui** | modifie 1996 (ord:96-21) | — (aucun nombre) | — (aucun nombre) | 571 | 496 | non |  |  |
| 99 | 161, 400 | — | — | non | 161, 400 | 151, 400 | 571 | 496 | oui | من 161 إلى 400 عامل: أربعة (04) مندوبين | de 151 à 400 travailleurs : 4 délégués |
| 100 | 30 | 30, 30 | **oui** | modifie 1996 (ord:96-21) | 30 | 30 | 571 | 496 | non |  |  |
| 101 | 3, 102 | 3, 102 | **oui** | non | « ثلاث » (= 3, en lettres) mais chiffre imprimé **(30)** ; 102 | 3 (« trois (3) ans ») ; 102 | 571 | 496 | oui | تدوم عضوية مندوبي المستخدمين ثلاث (30) سنوات | La durée du mandat des délégués du personnel est de trois (3) ans |
| 102 | — | — | non | non | — (aucun nombre ; « رئيس ونائب رئيس » = un président et un vice-président) | — (aucun nombre ; « un président et un vice-président ») | 571 | 497 | non |  |  |
| 103 | 3, 15 | 3, 15 | **oui** | non | 3 (« ثلاثة (03) أشهر ») ; 15 (« 15 يوما ») | 3 (« trois mois ») ; 15 (« quinze (15) jours ») | 571 | 497 | non |  |  |
| 104 | 3, 15, 30 | 3, 15, 30 | **oui** | non | 3 mois (« كل ثلاثة أشهر ») ; 30 (« ثلاثين (30) يوما ») ; 15 (« خمسة عشر (15) يوما ») | « trimestre » (= 3 mois) ; 30 (« trente (30) jours ») ; 15 (« quinze (15) jours ») | 571-572 | 497 | non |  |  |
| 105 | 3, 7 | 3, 7 | **oui** | non | 3 (« ثلاثة (03) أشهر ») ; 7 (« سبعة أيام », en lettres) ; 96 (renvoi) | 3 (« trois (03) mois ») ; 7 (« sept (7) jours ») ; 96 (renvoi) | 572 | 497 | non |  |  |

11 articles vérifiés.

## Écart confirmé : article 101

- **Texte arabe (JO arabe p. 571, col. de gauche)** : « المادة 101 : تدوم عضوية مندوبي المستخدمين ثلاث (30) سنوات … »
- **Texte français (JO français p. 496, col. de droite)** : « Art. 101. — La durée du mandat des délégués du personnel est de trois (3) ans, … »
- **Nature de l'écart** : dans l'édition arabe, le mot « ثلاث » (= trois) et le chiffre imprimé entre parenthèses « (30) » se contredisent ; le chiffre dit 30 ans, le mot et l'édition française disent 3 ans. Vérifié sur l'image de la page (rendue à 400 dpi), ce n'est pas une erreur d'OCR. Il s'agit d'une coquille d'impression de l'édition arabe de 1990 (« (30) » au lieu de « (03) »), pas d'une modification postérieure (l'article n'est pas modifié après 1990).
- **Lecture juridique** : la durée voulue est de 3 ans (mot arabe + texte français concordent).

## Notes de vérification (pages vérifiées à l'image)

- Arabe : pages imprimées 570, 571, 572 (PDF `A1990017.pdf`, pages 10 à 12).
- Français : pages imprimées 495, 496, 497 (PDF `F1990017.pdf`, pages 9 à 11).
- Les articles 94 et 104 s'étendent sur deux pages : art. 94 → AR 570-571, FR 495-496 ; art. 104 → AR 571-572 (le 2e alinéa, « 30 jours » / « 15 jours », est en page 572), FR 497.
- **Art. 97** : l'ancienne mention `oui` était une erreur. Les deux éditions de 1990 disent la même chose : 21 ans révolus (« 21 سنة كاملة » / « vingt et un (21) ans révolus »), plus d'un an d'ancienneté (« أكثر من سنة » / « plus d'une année »), premier degré (« الدرجة الاولى » / « premier degré »). La colonne WIPO (20, 21) vient du texte modifié après 1990 : elle ne sert pas de référence.
- **Art. 98, 102** : aucun nombre dans les deux éditions.
- **Art. 94 et 104** : « chaque trimestre » / « par trimestre » (FR) = « كل ثلاثة أشهر » (AR) : même durée écrite autrement.
- Limite : le PDF français local `F1990017.pdf` est tronqué (sans fin de fichier) ; ses pages 1 à 4 (JO 487 à 490) sont vides. Les pages 495 à 497 sont intactes et ont été lues.
- **Art. 99** : différence entre les deux éditions de 1990 : 161 à 400 travailleurs (AR) contre 151 à 400 travailleurs (FR), pages imprimées 571 et 496.
Relu par : Ikram

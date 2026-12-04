# Écarts entre l'édition arabe et l'édition française de la loi 90-11

Comparaison des nombres (délais, durées, taux, montants, seuils, dates) dans les deux éditions du **même JO n° 17 du 25/04/1990** :
- arabe : https://www.joradp.dz/FTP/jo-arabe/1990/A1990017.pdf
- français : https://www.joradp.dz/FTP/jo-francais/1990/F1990017.pdf

Méthode : `src/parse/comparer_nombres.py` liste les articles qui contiennent des nombres, puis chaque article est relu **sur l'image des deux PDF**. Le détail est dans `docs/ecarts/lot_1.md` à `lot_6.md`.

Nous parlons d'**écart constaté** : nous relevons la différence entre les deux éditions sans juger laquelle est fautive, sauf quand le texte lui-même le montre (voir « Lecture »).

## Avancement

| Lot | Articles | Relu par | Articles vérifiés | Écarts |
|---|---|---|---|---|
| 1 | 1 à 26 | Selssabil | 6 | 1 (art. 18) |
| 2 | 27 à 53 | Rihab | 10 | 0 |
| 3 | 54 à 79 | Nada | 5 | 0 |
| 4 | 80 à 105 | Ikram | 11 | 2 (art. 99, 101) |
| 5 | 106 à 131 | Hadil | 4 | 0 |
| 6 | 132 à 158 | Oum Keltoum | 18 | 2 (art. 150, 157) |

**Bilan : 54 articles vérifiés sur les 158 de la loi (ceux qui contiennent des nombres), 5 écarts constatés.**

## Écarts constatés

| Art. | Objet | Arabe (p.) | Français (p.) | Arabe | Français | Lecture |
|---|---|---|---|---|---|---|
| 18 | Période d'essai | 564 | 490 | « لمدة تجريبية لاتتعدى ستة (06) اشهر » | « une période d'essai dont la durée ne peut excéder dix (10) mois » | 6 mois contre 10 mois. Même valeur pour la haute qualification (12 mois). Aucun texte modificatif ne vise l'art. 18 : l'écart existe dès 1990. |
| 99 | Nombre de délégués du personnel | 571 | 496 | « من 161 الى 400 عامل : أربعة (04) مندوبين » | « de 151 à 400 travailleurs : 4 délégués » | La tranche précédente s'arrête à 150 dans les deux éditions. La version arabe laisse donc sans règle les organismes de 151 à 160 travailleurs ; la version française est continue. Vérifié sur l'image (Selssabil). |
| 101 | Durée du mandat des délégués | 571 | 496 | « تدوم عضوية مندوبي المستخدمين ثلاث (30) سنوات » | « La durée du mandat des délégués du personnel est de trois (3) ans » | Dans l'édition arabe, le mot « ثلاث » (3) et le chiffre « (30) » se contredisent. Le mot arabe et le français disent 3 ans : coquille d'impression probable « (30) » pour « (03) ». Vérifié sur l'image (Ikram). |
| 150 | Retard de paiement du salaire, récidive | 575 | 500 | « وبالحبس من ثلاثة (3) أشهر أو بإحدى هاتين العقوبتين فقط » | « et d'un emprisonnement d'un (1) mois à trois (3) mois, ou de l'une de ces deux (2) peines seulement » | Le français donne une fourchette (1 à 3 mois). L'arabe ne donne qu'une durée (3 mois), sans borne inférieure. Vérifié sur l'image p. 575 (Oum Keltoum). |
| 157 | Date de l'ordonnance 71-74 abrogée | 576 | 501 | « الأمر رقم 71-74 المؤرخ في 16 نوفمبر 1971 » | « l'ordonnance n° 71-74 du 8 novembre 1971 » | 16 contre 8 novembre. Les visas de la loi en français (p. 488) citent eux aussi le « 16 novembre 1971 » : le « 8 novembre » de l'art. 157 est une incohérence interne à l'édition française. |

## Ce que le système en fait

- Pour ces articles, la réponse cite les **deux éditions** et signale l'écart, au lieu d'en choisir une en silence.
- L'indicateur `divergence_ar_fr` du graphe marque ces articles (art. 18, 99, 101, 150, 157).
- L'art. 18 est aussi traité dans `docs/versions.md` et dans la note de `src/parse/corriger_fr.py`.

## Limites

- Seuls les **nombres** sont comparés. Une différence de sens sans nombre (mot, condition) n'est pas cherchée.
- Seule la loi 90-11 dans sa version de 1990 est comparée. Les textes modificatifs (ordonnance 96-21, etc.) ne le sont pas encore.

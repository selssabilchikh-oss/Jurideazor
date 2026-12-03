# Relecture des textes arabes

Généré par `python src/parse/relecture_ar.py fusionner` — ne pas modifier à la main.

Chaque article arabe est comparé au PDF du Journal officiel et corrigé à la main. Le texte OCR d'origine
est gardé (champ `contenu_ocr`) : la différence entre les deux mesure la qualité de l'OCR arabe
(OCR colonne par colonne, plusieurs lectures fusionnées : voir docs/ocr.md).

## Loi 90-11 (JO n° 17/1990)

| | Nombre |
|---|---|
| Articles du texte d'origine | 158 |
| Articles relus | 158 |
| dont saisis à la main (absents de l'OCR) | 3 : 20, 69, 100 |
| Articles pas encore relus (à ne pas citer) | 0 |
| Articles encore absents | 0 : — |
| CER de l'OCR (sur les articles relus) | 23.0% (7875 erreurs sur 34250 caractères) |
| Articles corrigés à la main (hors bruit invisible) | 148 / 155 |
| Nombres faux ou perdus par l'OCR | 22 / 167 (13.2%) |

## Ordonnance 96-21 (JO n° 43/1996)

| | Nombre |
|---|---|
| Articles du texte d'origine | 22 |
| Articles relus | 22 |
| dont saisis à la main (absents de l'OCR) | 0 : — |
| Articles pas encore relus (à ne pas citer) | 0 |
| Articles encore absents | 0 : — |
| CER de l'OCR (sur les articles relus) | 7.5% (616 erreurs sur 8227 caractères) |
| Articles corrigés à la main (hors bruit invisible) | 21 / 22 |
| Nombres faux ou perdus par l'OCR | 29 / 167 (17.4%) |

## Par lot

| Lot | Texte | Articles | Prévue | Relu par | Relus | Corrigés | CER | Nombres faux |
|---|---|---|---|---|---|---|---|---|
| 1 | Loi 90-11 | 1-26 | Selssabil | Selssabil | 26 / 26 | 23 | 23.0% | 0 |
| 2 | Loi 90-11 | 27-53 | Rihab | Rihab | 27 / 27 | 27 | 23.3% | 0 |
| 3 | Loi 90-11 | 54-79 | Nada | Nada | 26 / 26 | 25 | 36.4% | 1 |
| 4 | Loi 90-11 | 80-105 | Ikram | ikram | 26 / 26 | 23 | 25.9% | 1 |
| 5 | Loi 90-11 | 106-131 | Hadil | Hadil | 26 / 26 | 26 | 9.9% | 6 |
| 6 | Loi 90-11 | 132-158 | Oum Keltoum | Oum Keltoum | 27 / 27 | 26 | 17.8% | 14 |
| 7 | Ordonnance 96-21 | 1-22 | Selssabil | Selssabil | 22 / 22 | 21 | 7.5% | 29 |

## Articles corrigés

Nombres « perdus » : présents dans le PDF mais faux ou absents dans l'OCR. Nombres « en trop » : lus par l'OCR mais absents du PDF.

| Texte | Article | Relu par | Corrections (caractères) | Taux | Nombres perdus | Nombres en trop | Corrigé à la main |
|---|---|---|---|---|---|---|---|
| Loi 90-11 | 2 | Selssabil | 64 | 36.2% | — | 1, 3 | oui |
| Loi 90-11 | 3 | Selssabil | 54 | 23.0% | — | — | oui |
| Loi 90-11 | 4 | Selssabil | 87 | 25.3% | — | 0, 0, 2 | oui |
| Loi 90-11 | 5 | Selssabil | 25 | 9.7% | — | 1, 1, 2, 020, 10370 | oui |
| Loi 90-11 | 6 | Selssabil | 36 | 11.1% | — | 0, 0, 03 | oui |
| Loi 90-11 | 7 | Selssabil | 327 | 28.2% | — | 0, 01, 1 | oui |
| Loi 90-11 | 8 | Selssabil | 28 | 13.1% | — | 0, 00 | oui |
| Loi 90-11 | 9 | Selssabil | 2 | 3.3% | — | — | non (bruit invisible seulement) |
| Loi 90-11 | 10 | Selssabil | 1 | 2.1% | — | — | non (bruit invisible seulement) |
| Loi 90-11 | 11 | Selssabil | 3 | 2.1% | — | — | oui |
| Loi 90-11 | 12 | Selssabil | 163 | 33.8% | — | 1 | oui |
| Loi 90-11 | 13 | Selssabil | 85 | 22.4% | — | — | oui |
| Loi 90-11 | 14 | Selssabil | 83 | 54.6% | — | — | oui |
| Loi 90-11 | 15 | Selssabil | 26 | 7.7% | — | — | oui |
| Loi 90-11 | 16 | Selssabil | 43 | 45.7% | — | — | oui |
| Loi 90-11 | 17 | Selssabil | 108 | 32.4% | — | — | oui |
| Loi 90-11 | 18 | Selssabil | 49 | 20.6% | — | 0 | oui |
| Loi 90-11 | 19 | Selssabil | 53 | 22.4% | — | — | oui |
| Loi 90-11 | 21 | Selssabil | 68 | 54.4% | — | 0 | oui |
| Loi 90-11 | 23 | Selssabil | 43 | 13.4% | — | — | oui |
| Loi 90-11 | 24 | Selssabil | 46 | 35.9% | — | — | oui |
| Loi 90-11 | 25 | Selssabil | 2 | 1.6% | — | — | oui |
| Loi 90-11 | 26 | Selssabil | 31 | 43.7% | — | — | oui |
| Loi 90-11 | 27 | Rihab | 3 | 1.8% | — | — | oui |
| Loi 90-11 | 28 | Rihab | 11 | 11.7% | — | — | oui |
| Loi 90-11 | 29 | Rihab | 55 | 35.3% | — | 0 | oui |
| Loi 90-11 | 30 | Rihab | 77 | 55.8% | — | 1 | oui |
| Loi 90-11 | 31 | Rihab | 88 | 29.7% | — | — | oui |
| Loi 90-11 | 32 | Rihab | 81 | 86.2% | — | — | oui |
| Loi 90-11 | 33 | Rihab | 22 | 21.0% | — | — | oui |
| Loi 90-11 | 34 | Rihab | 34 | 70.8% | — | 0 | oui |
| Loi 90-11 | 35 | Rihab | 5 | 7.7% | — | — | oui |
| Loi 90-11 | 36 | Rihab | 171 | 123.0% | — | — | oui |
| Loi 90-11 | 37 | Rihab | 33 | 11.8% | — | — | oui |
| Loi 90-11 | 38 | Rihab | 7 | 3.6% | — | — | oui |
| Loi 90-11 | 39 | Rihab | 24 | 18.5% | — | — | oui |
| Loi 90-11 | 40 | Rihab | 57 | 26.6% | — | 0 | oui |
| Loi 90-11 | 41 | Rihab | 49 | 34.8% | — | — | oui |
| Loi 90-11 | 42 | Rihab | 20 | 10.8% | — | 0, 0, 2 | oui |
| Loi 90-11 | 43 | Rihab | 14 | 6.4% | — | 2 | oui |
| Loi 90-11 | 44 | Rihab | 2 | 2.5% | — | — | oui |
| Loi 90-11 | 45 | Rihab | 61 | 33.0% | — | 0 | oui |
| Loi 90-11 | 46 | Rihab | 26 | 8.2% | — | 0, 1 | oui |
| Loi 90-11 | 47 | Rihab | 10 | 6.8% | — | — | oui |
| Loi 90-11 | 48 | Rihab | 1 | 1.5% | — | — | oui |
| Loi 90-11 | 49 | Rihab | 4 | 7.0% | — | — | oui |
| Loi 90-11 | 50 | Rihab | 3 | 3.2% | — | 1 | oui |
| Loi 90-11 | 51 | Rihab | 3 | 2.8% | — | — | oui |
| Loi 90-11 | 52 | Rihab | 30 | 21.7% | — | 0 | oui |
| Loi 90-11 | 53 | Rihab | 58 | 28.4% | — | — | oui |
| Loi 90-11 | 54 | Nada | 260 | 36.3% | — | — | oui |
| Loi 90-11 | 55 | Nada | 3 | 1.6% | — | — | oui |
| Loi 90-11 | 56 | Nada | 294 | 227.9% | — | 0, 2, 03 | oui |
| Loi 90-11 | 57 | Nada | 5 | 1.9% | — | — | oui |
| Loi 90-11 | 58 | Nada | 58 | 34.9% | — | 0 | oui |
| Loi 90-11 | 59 | Nada | 127 | 95.5% | — | — | oui |
| Loi 90-11 | 60 | Nada | 2 | 1.3% | — | — | oui |
| Loi 90-11 | 61 | Nada | 84 | 65.1% | — | 1, 2 | oui |
| Loi 90-11 | 62 | Nada | 7 | 5.1% | — | — | oui |
| Loi 90-11 | 63 | Nada | 44 | 41.5% | — | 0320 | oui |
| Loi 90-11 | 64 | Nada | 10 | 2.4% | — | — | oui |
| Loi 90-11 | 65 | Nada | 35 | 23.0% | 64 | 4 | oui |
| Loi 90-11 | 66 | Nada | 31 | 11.1% | — | 0, 0, 1, 3 | oui |
| Loi 90-11 | 67 | Nada | 102 | 36.8% | — | — | oui |
| Loi 90-11 | 68 | Nada | 653 | 302.3% | — | 0, 1 | oui |
| Loi 90-11 | 70 | Nada | 52 | 12.2% | — | — | oui |
| Loi 90-11 | 71 | Nada | 9 | 4.2% | — | 1, 1 | oui |
| Loi 90-11 | 72 | Nada | 4 | 1.1% | — | — | oui |
| Loi 90-11 | 73 | Nada | 1 | 0.5% | — | — | oui |
| Loi 90-11 | 74 | Nada | 21 | 8.1% | — | — | oui |
| Loi 90-11 | 75 | Nada | 2 | 1.1% | — | — | oui |
| Loi 90-11 | 76 | Nada | 1 | 0.7% | — | — | oui |
| Loi 90-11 | 77 | Nada | 7 | 3.0% | — | — | oui |
| Loi 90-11 | 78 | Nada | 320 | 207.8% | — | 0, 2, 08, 75 | oui |
| Loi 90-11 | 79 | Nada | 30 | 9.9% | — | — | oui |
| Loi 90-11 | 80 | ikram | 312 | 354.5% | — | 1, 1 | oui |
| Loi 90-11 | 81 | ikram | 46 | 14.3% | — | 0, 0 | oui |
| Loi 90-11 | 82 | ikram | 2 | 1.5% | — | — | oui |
| Loi 90-11 | 83 | ikram | 4 | 3.3% | — | 2, 2 | oui |
| Loi 90-11 | 84 | ikram | 1 | 1.1% | — | — | oui |
| Loi 90-11 | 85 | ikram | 32 | 51.6% | — | — | oui |
| Loi 90-11 | 86 | ikram | 63 | 52.9% | — | — | oui |
| Loi 90-11 | 87 | ikram | 119 | 39.3% | — | 1, 3 | oui |
| Loi 90-11 | 88 | ikram | 1 | 1.5% | — | — | oui |
| Loi 90-11 | 89 | ikram | 2 | 1.4% | — | — | oui |
| Loi 90-11 | 90 | ikram | 44 | 33.6% | — | 0 | oui |
| Loi 90-11 | 91 | ikram | 56 | 25.5% | — | — | oui |
| Loi 90-11 | 92 | ikram | 76 | 38.2% | — | 91, 92, 99 | oui |
| Loi 90-11 | 93 | ikram | 23 | 18.7% | — | — | oui |
| Loi 90-11 | 94 | ikram | 193 | 12.9% | 4 | 1, 2, 2, 2 | oui |
| Loi 90-11 | 95 | ikram | 1 | 0.5% | — | — | oui |
| Loi 90-11 | 96 | ikram | 41 | 20.0% | — | — | oui |
| Loi 90-11 | 97 | ikram | 7 | 1.4% | — | 1 | oui |
| Loi 90-11 | 99 | ikram | 515 | 197.3% | — | 1, 30, 30, 102 | oui |
| Loi 90-11 | 101 | ikram | 70 | 15.7% | — | — | oui |
| Loi 90-11 | 103 | ikram | 9 | 3.4% | — | 0 | oui |
| Loi 90-11 | 104 | ikram | 58 | 9.6% | — | 0, 3 | oui |
| Loi 90-11 | 105 | ikram | 69 | 25.7% | — | 2, 10 | oui |
| Loi 90-11 | 106 | Hadil | 7 | 3.2% | — | — | oui |
| Loi 90-11 | 107 | Hadil | 3 | 2.4% | — | — | oui |
| Loi 90-11 | 108 | Hadil | 6 | 3.4% | — | — | oui |
| Loi 90-11 | 109 | Hadil | 1 | 0.9% | — | — | oui |
| Loi 90-11 | 110 | Hadil | 8 | 6.9% | — | — | oui |
| Loi 90-11 | 111 | Hadil | 3 | 2.9% | — | — | oui |
| Loi 90-11 | 112 | Hadil | 6 | 4.8% | — | — | oui |
| Loi 90-11 | 113 | Hadil | 49 | 37.4% | — | 1, 2 | oui |
| Loi 90-11 | 114 | Hadil | 107 | 26.4% | — | — | oui |
| Loi 90-11 | 115 | Hadil | 11 | 6.3% | — | 0 | oui |
| Loi 90-11 | 116 | Hadil | 6 | 3.7% | — | — | oui |
| Loi 90-11 | 117 | Hadil | 15 | 7.5% | — | — | oui |
| Loi 90-11 | 118 | Hadil | 13 | 6.1% | — | 0 | oui |
| Loi 90-11 | 119 | Hadil | 31 | 20.4% | — | 1 | oui |
| Loi 90-11 | 120 | Hadil | 108 | 13.9% | 7, 10, 11, 12, 13, 14 | 0, 1, 2, 3 | oui |
| Loi 90-11 | 121 | Hadil | 11 | 11.0% | — | 1 | oui |
| Loi 90-11 | 122 | Hadil | 50 | 22.4% | — | — | oui |
| Loi 90-11 | 123 | Hadil | 4 | 1.4% | — | — | oui |
| Loi 90-11 | 124 | Hadil | 6 | 3.1% | — | — | oui |
| Loi 90-11 | 125 | Hadil | 32 | 25.4% | — | 2 | oui |
| Loi 90-11 | 126 | Hadil | 29 | 5.9% | — | 0, 2 | oui |
| Loi 90-11 | 127 | Hadil | 4 | 3.7% | — | — | oui |
| Loi 90-11 | 128 | Hadil | 2 | 1.1% | — | — | oui |
| Loi 90-11 | 129 | Hadil | 5 | 2.3% | — | — | oui |
| Loi 90-11 | 130 | Hadil | 3 | 3.8% | — | — | oui |
| Loi 90-11 | 131 | Hadil | 6 | 4.4% | — | — | oui |
| Loi 90-11 | 132 | Oum Keltoum | 14 | 8.8% | — | 0 | oui |
| Loi 90-11 | 133 | Oum Keltoum | 21 | 8.1% | — | — | oui |
| Loi 90-11 | 134 | Oum Keltoum | 99 | 59.6% | — | 0, 2 | oui |
| Loi 90-11 | 135 | Oum Keltoum | 44 | 29.5% | — | 2 | oui |
| Loi 90-11 | 136 | Oum Keltoum | 44 | 33.3% | — | — | oui |
| Loi 90-11 | 137 | Oum Keltoum | 29 | 23.2% | — | 0, 0 | oui |
| Loi 90-11 | 139 | Oum Keltoum | 3 | 2.0% | — | — | oui |
| Loi 90-11 | 140 | Oum Keltoum | 17 | 5.5% | 15 | 5 | oui |
| Loi 90-11 | 141 | Oum Keltoum | 2 | 1.3% | — | — | oui |
| Loi 90-11 | 142 | Oum Keltoum | 22 | 6.5% | 000, 10, 17 | 0, 7, 21000 | oui |
| Loi 90-11 | 143 | Oum Keltoum | 7 | 2.4% | — | — | oui |
| Loi 90-11 | 144 | Oum Keltoum | 5 | 3.3% | 2000 | 0 | oui |
| Loi 90-11 | 145 | Oum Keltoum | 4 | 2.9% | — | — | oui |
| Loi 90-11 | 146 | Oum Keltoum | 14 | 7.5% | 2000 | 0, 0, 1 | oui |
| Loi 90-11 | 147 | Oum Keltoum | 3 | 1.8% | — | — | oui |
| Loi 90-11 | 148 | Oum Keltoum | 5 | 2.4% | — | 2 | oui |
| Loi 90-11 | 149 | Oum Keltoum | 17 | 4.8% | — | — | oui |
| Loi 90-11 | 150 | Oum Keltoum | 105 | 38.7% | 2000, 4000 | — | oui |
| Loi 90-11 | 151 | Oum Keltoum | 8 | 2.9% | — | 1 | oui |
| Loi 90-11 | 152 | Oum Keltoum | 52 | 24.4% | — | — | oui |
| Loi 90-11 | 153 | Oum Keltoum | 2 | 1.6% | — | — | oui |
| Loi 90-11 | 154 | Oum Keltoum | 2 | 0.9% | — | — | oui |
| Loi 90-11 | 155 | Oum Keltoum | 40 | 15.6% | — | — | oui |
| Loi 90-11 | 156 | Oum Keltoum | 2 | 1.3% | — | — | oui |
| Loi 90-11 | 157 | Oum Keltoum | 409 | 51.6% | 75, 82 | 0, 0, 0, 1, 1, 1, 1, 2, 2, 5, 7, 9, 13 | oui |
| Loi 90-11 | 158 | Oum Keltoum | 97 | 70.8% | 21, 26, 1410, 1990 | — | oui |
| Ordonnance 96-21 | 1 | Selssabil | 4 | 4.2% | 1990 | 0 | oui |
| Ordonnance 96-21 | 2 | Selssabil | 10 | 5.4% | 12, 90 | 0, 2 | oui |
| Ordonnance 96-21 | 3 | Selssabil | 15 | 3.7% | — | — | oui |
| Ordonnance 96-21 | 4 | Selssabil | 7 | 4.6% | 90 | 0 | oui |
| Ordonnance 96-21 | 5 | Selssabil | 55 | 11.1% | 90 | 0, 1 | oui |
| Ordonnance 96-21 | 6 | Selssabil | 11 | 4.2% | — | — | oui |
| Ordonnance 96-21 | 7 | Selssabil | 6 | 2.4% | — | — | oui |
| Ordonnance 96-21 | 8 | Selssabil | 59 | 13.0% | — | 0, 1, 1, 1, 4 | oui |
| Ordonnance 96-21 | 9 | Selssabil | 58 | 7.2% | 1990 | 0, 0, 1, 1 | oui |
| Ordonnance 96-21 | 10 | Selssabil | 105 | 29.6% | 90, 91 | 0, 0, 1, 1 | oui |
| Ordonnance 96-21 | 11 | Selssabil | 21 | 6.6% | 91, 92, 93 | 0, 1, 923 | oui |
| Ordonnance 96-21 | 12 | Selssabil | 12 | 3.8% | 90, 94 | 4, 5, 9, 890 | oui |
| Ordonnance 96-21 | 13 | Selssabil | 22 | 10.3% | 90, 97 | 0, 0, 0 | oui |
| Ordonnance 96-21 | 14 | Selssabil | 61 | 4.3% | — | 000, 2 | oui |
| Ordonnance 96-21 | 15 | Selssabil | 16 | 5.3% | 90 | 0, 000 | oui |
| Ordonnance 96-21 | 16 | Selssabil | 10 | 4.0% | 90 | 0 | oui |
| Ordonnance 96-21 | 17 | Selssabil | 81 | 11.1% | 1990 | 1, 19960 | oui |
| Ordonnance 96-21 | 18 | Selssabil | 35 | 17.6% | 115, 120, 124, 125, 128, 133 | 4, 5, 1133 | oui |
| Ordonnance 96-21 | 19 | Selssabil | 11 | 4.1% | 90 | 0 | oui |
| Ordonnance 96-21 | 20 | Selssabil | 9 | 2.7% | 11, 90, 143 | 3, 11790 | oui |
| Ordonnance 96-21 | 21 | Selssabil | 8 | 2.2% | 146 | 6 | oui |

## Articles pas encore relus

- Loi 90-11 : aucun, tout le texte est relu
- Ordonnance 96-21 : aucun, tout le texte est relu

# OCR des textes scannés du JORADP — ordonnance 96-21

## Pourquoi
6 des 7 textes qui modifient la loi 90-11 datent d'avant 2002 : les PDF du JORADP sont des **scans** (images), sans texte. Il faut un OCR pour les intégrer au corpus. Nous avons commencé par l'**ordonnance 96-21** (JO n° 43/1996, pages 6 à 8), qui modifie l'article 12 (CDD) au cœur de notre question-test.

## Méthode
- Script : `src/collect/ocr.py` (PyMuPDF → image 300 dpi → Tesseract 5, langue `fra`)
- Référence : articles 1er à 6 de l'ordonnance (2 173 caractères, 45 nombres, 11 en-têtes d'articles), transcrits à partir de l'image de la page 6 et vérifiés sur le PDF : `eval/ocr/reference_96_21.txt`
- Mesure : `eval/ocr/mesure_ocr.py`
  - **CER** : distance d'édition / longueur de la référence
  - **Nombres** : nombres de la référence retrouvés à l'identique dans l'OCR
  - **En-têtes** : « Art. N » retrouvés (nécessaires au découpage en articles)

Commande :
```
python src/collect/ocr.py data/raw/F1996043.pdf 6 8 [--colonnes] --out <fichier>
python eval/ocr/mesure_ocr.py eval/ocr/reference_96_21.txt <fichier>
```

## Résultats

| Version | Méthode | CER | Nombres | En-têtes |
|---|---|---|---|---|
| v1 | page entière (psm 3) | 7,32 % | 34/45 (76 %) | 8/11 |
| **v2** | **en-tête de page retiré + colonne par colonne (psm 6)** | **2,62 %** | **40/45 (89 %)** | 8/11 |

## Erreurs observées

**v1 (page entière)**
- Lignes entières perdues, toujours la **première ligne d'un article** : « "Art. 12 bis. — En vertu des attributions… » et « Art. 4. — L'article 13 de la loi… »
- L'en-tête de page « 10 juillet 1996 » inséré au milieu de l'article 2 (nombres ajoutés : 10, 1996)
- Traits du cadre lus comme « | »

**Restent en v2**
- Chiffres lus comme des lettres : « 1er » → « ler », « 5ème » → « Sème »
- Lignes en pointillés (« "Art. 13. — ……… ») mal lues : les en-têtes Art. 12, Art. 13 et Art. 31 de ces lignes sont perdus

## Conclusion
- Un CER faible cache des erreurs graves : en v1, **1 nombre sur 4** est faux ou perdu, alors que ce sont les nombres (articles, durées, dates) qui portent le sens juridique.
- Lire chaque colonne séparément divise les erreurs par 3 et retrouve les lignes perdues.
- **On ne peut pas utiliser l'OCR brut** : chaque texte scanné doit être relu, en priorité les nombres et les en-têtes d'articles.

## Suite prévue
- Règles de correction simples après l'OCR (« ler » → « 1er », lettre devant « ème » → chiffre)
- Appliquer la v2 aux 5 autres textes modificatifs scannés (semaine 5, suivi des versions)
- OCR arabe (`--lang ara`) pour l'édition arabe, avec Nada

## OCR de l'édition arabe de la loi 90-11 (JO n° 17/1990)

| Version | Méthode | Articles retrouvés |
|---|---|---|
| v1 | page entière | 144 / 158 |
| v2 | colonne de droite d'abord + détection de l'espace entre les colonnes + fusion de 3 lectures (300 dpi, 400 dpi, psm 4) | 155 / 158 |

- Les lignes perdues sont surtout celles qui commencent par « المادة » en gras.
- Chaque lecture perd des articles différents : la fusion garde, pour chaque
  article, la première lecture qui l'a trouvé (champ « source » dans articles.json).
- Les articles complétés ont été comparés au texte français : même contenu.
- Manquent encore : art. 20, 69, 100.
- Erreurs de chiffres restantes (ex. art. 101 : « (30) » au lieu de « (3) ») :
  le texte arabe doit être relu avant d'être cité.

Commandes :
python src/collect/ocr.py data/raw/A1990017.pdf 2 16 --colonnes --lang ara --out data/processed/ar/loi_90_11_ar_v2_300dpi.txt
python src/collect/ocr.py data/raw/A1990017.pdf 2 16 --colonnes --lang ara --dpi 400 --out data/processed/ar/loi_90_11_ar_v2_400dpi.txt
python src/collect/ocr.py data/raw/A1990017.pdf 2 16 --colonnes --lang ara --psm 4 --out data/processed/ar/loi_90_11_ar_v2_psm4.txt
python src/parse/split_articles_ar.py data/processed/ar/loi_90_11_ar_v2_300dpi.txt data/processed/ar/loi_90_11_ar_v2_400dpi.txt data/processed/ar/loi_90_11_ar_v2_psm4.txt data/processed/ar/loi_90_11_ar.txt
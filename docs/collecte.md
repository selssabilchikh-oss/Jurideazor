# Collecte JORADP

**Responsable :** Nada · **Branches :** `feature/collecte` (S1), `feature/corpus-arabe` (S2)

## 1. robots.txt et conditions d'utilisation

- `https://www.joradp.dz/robots.txt` **n'existe pas** (404, vérifié le 11/11/2026) : aucune règle d'exclusion.
- **Aucune page** de conditions d'utilisation ou de mentions légales trouvée sur le site.

Nous restons prudents : **pause de 3 s** entre deux requêtes, **un seul PDF à la fois**, User-Agent qui identifie
le projet, et **aucun re-téléchargement** d'un fichier déjà présent.

## 2. Liens des PDF

Trouvés dans le script du site (`/JVS/Journal.js`) :

```
français : https://www.joradp.dz/FTP/jo-francais/{année}/F{année}{numéro sur 3 chiffres}.pdf
arabe    : https://www.joradp.dz/FTP/jo-arabe/{année}/A{année}{numéro sur 3 chiffres}.pdf
```

Ce modèle fonctionne aussi pour les numéros anciens que nous avons collectés (1990, 1991).

## 3. Scripts

| Script | Rôle |
|---|---|
| `src/collect/download_jo.py` | Télécharge des numéros du JO dans `data/raw/pdf/` et écrit les métadonnées (lien source, taille, SHA-256) dans `data/processed/jo_metadata.json`. |
| `src/collect/extract_text.py` | Extrait le texte des PDF avec PyMuPDF dans `data/raw/txt/`, avec un rapport de qualité. |
| `src/collect/ocr.py` | OCR (Tesseract) des PDF scannés. |

```bash
python src/collect/download_jo.py                                  # 2 derniers numéros
python src/collect/download_jo.py --annee 1996 --numeros 43        # un numéro précis
python src/collect/download_jo.py --annee 1990 --numeros 17 --langue ar
python src/collect/extract_text.py
```

La collecte peut être relancée **sans doublons** : un PDF déjà présent n'est pas re-téléchargé.
Les dossiers `data/raw/` sont ignorés par Git : chacun relance les scripts pour obtenir les PDF.

**Problème rencontré :** le serveur JORADP est lent (55 s pour un PDF de 1 Mo). Solution : téléchargement par
morceaux (`stream=True`) avec 3 essais. Le même fichier passe en ~5 s.

## 4. Numéros collectés (10)

| Texte | JO | Langue | Fichier |
|---|---|---|---|
| Loi 90-11 | n° 17 du 25/04/1990 | arabe | `A1990017.pdf` (pages 2 à 16) |
| Loi 91-29 | n° 68 du 25/12/1991 | français | `F1991068.pdf` |
| D.L. 94-03 | n° 20 du 13/04/1994 | français | `F1994020.pdf` |
| D.L. 94-09 | n° 34 du 01/06/1994 | français | `F1994034.pdf` |
| Ord. 96-21 | n° 43 du 10/07/1996 | français + arabe | `F1996043.pdf`, `A1996043.pdf` (pages 7 à 11) |
| Ord. 97-02 et 97-03 | n° 3 du 12/01/1997 | français | `F1997003.pdf` |
| Loi 22-16 | n° 49 du 20/07/2022 | français | `F2022049.pdf` |
| Test S1 (numéros récents) | n° 76 et 77 de 2026 | français | `F2026076.pdf`, `F2026077.pdf` |

Les textes modificatifs viennent de la liste de `docs/versions.md`.

## 5. Qualité du texte

### PDF récents (2026) : PyMuPDF

- Vrai texte (pas de scan), **accents corrects**, 2 colonnes lues dans le bon ordre.
- À nettoyer : en-tête répété sur chaque page, sommaire avec `.......`, tableaux, page de couverture.
- Ces 2 numéros ne contiennent **aucun texte de droit du travail** (crédits, nominations…) :
  le filtre est nécessaire, et un simple mot-clé ne suffit pas (« effectifs par **emploi** »).

### PDF arabes (1990, 1996) : OCR

Les PDF arabes sont **entièrement scannés** (0 caractère avec PyMuPDF). OCR avec Tesseract (`ara`),
sans l'option `--colonnes` de `ocr.py` (elle lit la colonne de gauche en premier, ce qui est faux pour l'arabe).
Résultats dans `data/processed/ar/`.

- Loi 90-11 : **127 articles sur 158** reconnus directement. Les autres sont présents mais le mot « المادة »
  est mal lu (ex. `الملدة 157`).
- Erreurs fréquentes : chiffres inversés ou perdus (`11-90` au lieu de `90-11`), points des lettres
  (`سئة` au lieu de `سنة`).

#### Mesure manuelle du taux d'erreur

j'ai compare 5 ligne de la page 8 du pdf avec de ocr mot a mot 
les mots :45 faux: 2 taux :4.4%
nombre : 7 faux: 1 taux: 14.3%
les nombres sont 3 fois plus souvent faux que les mots , alors que ce sont les informations les plus importants 

**Conclusion :** le texte arabe est utile pour la recherche par mots, mais **les chiffres ne sont pas fiables**.
Pour citer un article, il faut s'appuyer sur la version française ou vérifier dans le PDF.
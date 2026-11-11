# Collecte JORADP — Semaine 1

**Responsable :** Nada · **Branche :** `feature/collecte` · **Date :** 11/11/2026

## 1. Objectif

Démontrer une collecte automatique sur quelques numéros du Journal officiel (JORADP) :
télécharger 2 numéros récents (édition française) et en extraire le texte avec PyMuPDF.

## 2. robots.txt et conditions d'utilisation

| Vérification | Résultat |
|---|---|
| `https://www.joradp.dz/robots.txt` | **N'existe pas** (erreur 404, vérifié le 11/11/2026) : aucune règle d'exclusion n'est déclarée pour les robots. |
| Conditions d'utilisation / mentions légales | **Aucune page trouvée** sur le site (`/HFR/Mentions.htm`, `/HFR/Conditions.htm`, `/HFR/Copyright.htm` → 404 ; rien dans l'accueil ni dans l'aide `/HFR/Help.htm`). |
| Nature du contenu | Textes officiels publiés par le Secrétariat Général du Gouvernement, en accès libre. |

L'absence de robots.txt ne veut pas dire « tout est permis ». Nous appliquons donc les règles de prudence
demandées dans le cahier des charges :

- **pause de 3 secondes** entre deux requêtes ;
- **un seul PDF à la fois**, aucun téléchargement en parallèle ;
- **User-Agent explicite** qui identifie le projet (`Jurideazor/0.1 (projet etudiant M1 IA, Universite Constantine 2)`) ;
- **pas de re-téléchargement** d'un fichier déjà présent ;
- uniquement les pages publiques (accueil + PDF), pas de moteur de recherche du site.

## 3. Comment le site organise les PDF

En lisant le script du site (`/JVS/Journal.js`, fonction `JoOpen`), on trouve le modèle des liens pour
l'édition française à partir de 1994 :

```
https://www.joradp.dz/FTP/jo-francais/{année}/F{année}{numéro sur 3 chiffres}.pdf
exemple : https://www.joradp.dz/FTP/jo-francais/2026/F2026077.pdf
```

Les années plus anciennes utilisent d'autres dossiers (`/Jo6283/`, `/Jo8499/`) et sont découpées page par page.

La page d'accueil (`/HFR/Accueil.htm`) liste les derniers numéros sous la forme
« Journal officiel n° 77 du 04 Novembre 2026 » : le script la lit pour trouver les numéros récents.

## 4. Numéros collectés

| Id | N° | Date | Pages | Taille | Lien source |
|---|---|---|---|---|---|
| JO-2026-076 | 76 | 29/10/2026 | 26 | 1,1 Mo | [F2026076.pdf](https://www.joradp.dz/FTP/jo-francais/2026/F2026076.pdf) |
| JO-2026-077 | 77 | 04/11/2026 | 32 | 265 Ko | [F2026077.pdf](https://www.joradp.dz/FTP/jo-francais/2026/F2026077.pdf) |

Les métadonnées complètes (lien source, taille, empreinte SHA-256, date de collecte) sont dans
[`data/processed/jo_metadata.json`](../data/processed/jo_metadata.json).

## 5. Scripts

| Script | Rôle |
|---|---|
| [`src/collect/download_jo.py`](../src/collect/download_jo.py) | Lit l'accueil, télécharge les N derniers numéros dans `data/raw/pdf/`, écrit les métadonnées. |
| [`src/collect/extract_text.py`](../src/collect/extract_text.py) | Extrait le texte de chaque PDF avec PyMuPDF dans `data/raw/txt/`, avec un repère `=== PAGE n ===` par page, et écrit un rapport de qualité. |

Lancer (depuis la racine du projet, avec l'environnement activé) :

```bash
python src/collect/download_jo.py              # 2 derniers numéros
python src/collect/download_jo.py --nombre 5   # 5 derniers
python src/collect/download_jo.py --annee 2026 --numeros 70 71
python src/collect/extract_text.py
```

Les dossiers `data/raw/pdf/` et `data/raw/txt/` sont ignorés par Git : chacun relance les scripts pour les obtenir.

### Collecte rejouable sans doublons

- Un PDF déjà présent n'est pas re-téléchargé (testé : le 2ᵉ lancement affiche `[deja present]` pour les 2 numéros).
- Les métadonnées sont indexées par identifiant (`JO-2026-077`) : relancer ne crée pas de doublon.
- Le téléchargement passe par un fichier temporaire `.part`, renommé seulement si la taille reçue est complète :
  une coupure ne laisse jamais de PDF à moitié téléchargé.

## 6. Qualité du texte extrait (PyMuPDF)

| Numéro | Pages | Caractères | Pages sans texte | Caractères suspects |
|---|---|---|---|---|
| F2026076 | 26 | 113 577 | 0 | 0 |
| F2026077 | 32 | 133 082 | 0 | 0 |

Détail dans [`data/processed/jo_extraction.json`](../data/processed/jo_extraction.json).

**Ce qui marche bien**

- Les PDF récents contiennent du **vrai texte** (pas des scans) : pas besoin d'OCR.
- Les **accents sont corrects** (é, è, ç, ï…) : aucun caractère cassé détecté.
- La **mise en page en 2 colonnes** est lue dans le bon ordre (vérifié à la main sur la page 6 du n° 76).
- Les repères d'articles sont lisibles (`Article 1er. —`, `Art. 2. —`) : utile pour le découpage en articles.

**Problèmes à traiter au nettoyage**

1. **En-tête répété sur chaque page** : `JOURNAL OFFICIEL DE LA REPUBLIQUE ALGERIENNE N° 76`, la date hégirienne
   et grégorienne, et le numéro de page. À supprimer avant le découpage.
2. **Un article peut être coupé entre deux pages** (ou deux colonnes) : il faut recoller le texte après avoir
   enlevé les en-têtes.
3. **Sommaire (page 2-3)** : lignes avec de longues suites de points `.......` et numéros de page séparés.
   Il ne faut pas le confondre avec le texte lui-même.
4. **Tableaux** (états annexes, effectifs par emploi) : les cellules sortent une par ligne, l'ordre est difficile à lire.
   Ils ne concernent pas le droit du travail dans ces deux numéros.
5. **Page 1** : couverture avec tarifs d'abonnement et adresses, à ignorer.

## 7. Contenu de ces deux numéros (aperçu pour le filtrage)

Ces deux numéros contiennent surtout des **transferts de crédits**, des **déclassements de terres**, des
**nominations / fins de fonctions** et des arrêtés fixant les **effectifs par emploi** d'administrations.
Le seul texte lié au ministère du Travail est un arrêté de **délégation de signature à l'inspecteur général du
travail** (n° 76), qui est une décision administrative et pas une règle du droit du travail.

→ Ces numéros montrent bien la nécessité du filtre : la grande majorité des textes d'un numéro est hors
périmètre. Le mot « emploi » apparaît souvent sans rapport avec le droit du travail (« effectifs par emploi »),
donc un filtre par simple mot-clé ne suffira pas.

## 8. Problème rencontré

Le serveur JORADP est **lent et irrégulier** : le même PDF de 1,1 Mo a pris 1 s avec `curl` et 55 s avec un
simple `requests.get`. Solution : téléchargement en flux (`stream=True`) par morceaux de 64 Ko, délai maximum
de 60 s, et 3 essais en cas d'échec. Le même fichier passe alors en ~5 s.

## 9. Suite proposée

- Découper chaque numéro en **textes séparés** (repérer « Décret exécutif n° … », « Arrêté du … »)
  avec leurs métadonnées : type, numéro, date, n° du JO, page, lien source.
- Écrire le **filtre droit du travail** et le mesurer sur 20 textes vérifiés à la main.
- Collecter les numéros qui ont publié la **loi 90-11** et ses modifications (liste préparée par Rihab).

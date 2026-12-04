
# Graphe juridique — Jurideazor

## 1. Présentation

Le module Graphe de Jurideazor permet de représenter les textes juridiques, leurs articles, leurs différentes versions et les relations entre eux.

Le graphe est construit avec la bibliothèque Python **NetworkX** et exporté aux formats JSON et GraphML.

L'ontologie utilisée est définie dans `data/graph/ontologie.json` (version 1.1).

## 2. Ordre d'exécution

Depuis la racine du projet, exécuter les commandes suivantes dans l'ordre :

### Étape 1 — Extraction des entités

```bash
python src/graph/extraire_entites.py
```

Ce script extrait :
- Les références entre articles (`renvoie_a`).
- Les notions juridiques associées aux articles (`concerne`).

Les relations extraites sont enregistrées dans :

`data/processed/relations_entites.json`

### Étape 2 — Construction du graphe

```bash
python src/graph/build_graph.py
```

Ce script construit le graphe à partir des textes, des articles, des versions, des relations juridiques et des entités extraites.

Les fichiers générés sont :
- `data/graph/graphe.json`
- `data/graph/graphe.graphml`

### Étape 3 — Vérification du graphe

```bash
python src/graph/verifier_graphe.py
```

Ce script vérifie la structure du graphe et sa conformité aux contrôles de l'ontologie. Il prend en charge les anciennes versions et les nouvelles versions temporelles.

### Vérification complémentaire des relations juridiques

```bash
python src/graph/verifier_relations.py
```

Ce script vérifie les relations contenues dans `data/processed/relations.json`, notamment les types de relations, les nœuds, les attributs obligatoires, les doublons et la cohérence des rangs juridiques.

## 3. Statistiques du graphe

Résultats obtenus lors de la dernière exécution de `build_graph.py`, après l'intégration des 12 versions temporelles provenant de `data/processed/versions.json`.

### Nœuds par classe

| Classe | Nombre |
|---|---:|
| Texte | 14 |
| Article | 211 |
| Version | 387 |
| Notion | 24 |
| **Total** | **636** |

### Relations par type

| Type de relation | Nombre |
|---|---:|
| contient | 211 |
| a_version | 387 |
| modifie | 35 |
| ajoute | 21 |
| abroge | 7 |
| applique | 4 |
| renvoie_a | 46 |
| concerne | 136 |
| **Total** | **847** |

### Versions temporelles

Le fichier `data/processed/versions.json` contient 12 enregistrements de versions temporelles concernant 4 articles, en français et en arabe.

Chaque version temporelle possède :
- Un identifiant basé sur l'article, la date de début et la langue.
- Une date de début (`date_debut`) et une date de fin (`date_fin`).
- La langue (`fr` ou `ar`).
- La référence du texte source (`texte_source`).
- Les informations du Journal officiel (`jo`, `page`).
- Le contenu et le statut de la version.
- Une origine identifiée par `versions.json`.

Exemple d'identifiant :

`loi:90-11/art:12/v:1996-07-09/fr`

Les anciennes versions sont conservées. Les 12 nouvelles versions sont ajoutées sans remplacer les versions existantes.

### Résultat de la vérification

- Nombre de nœuds : 636
- Nombre de relations : 847
- Versions temporelles ajoutées : 12
- Anciennes versions conservées : 375
- Versions temporelles reliées à un article existant : 12/12
- Identifiants des versions temporelles uniques : Oui
- Avertissements lors de la construction : 0
- Vérification structurelle : 0 erreur
- Vérification de l'ontologie : OK
- Tests des règles juridiques : 13/13 OK

Ces statistiques correspondent à la génération actuelle du graphe après l'intégration des versions temporelles.

## 4. Fichiers d'export

Le graphe est exporté dans les fichiers suivants :

- `data/graph/graphe.json` : export JSON du graphe.
- `data/graph/graphe.graphml` : export GraphML, exploitable avec des outils de visualisation et d'analyse de graphes.

Le fichier JSON constitue le principal fichier d'export utilisé par le projet.

## 5. Sources des articles complémentaires

Le fichier `data/processed/articles_sources.json` contient quatre articles complémentaires issus de textes juridiques publiés au Journal officiel de la République algérienne.

| Identifiant | Texte juridique | Source |
|---|---|---|
| `dl:94-09/art:35` | Décret législatif 94-09 | JO n° 34 du 1er juin 1994 |
| `lf:2015/art:89` | Loi de finances pour 2015 | JO n° 78 du 31 décembre 2014 |
| `lf:2015/art:90` | Loi de finances pour 2015 | JO n° 78 du 31 décembre 2014 |
| `loi:22-16/art:2` | Loi 22-16 | JO n° 49 du 20 juillet 2022 |

Ces articles complètent les données juridiques utilisées pour construire le graphe.

## 6. Utilisation de l'intelligence artificielle

IA utilisée : ChatGPT (OpenAI), comme outil d'assistance à la programmation, à la correction du code et à la rédaction de la documentation. Les scripts, leurs résultats et leur validation ont été examinés dans le cadre du projet.

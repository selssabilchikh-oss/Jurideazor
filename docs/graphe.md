
# Graphe juridique — Jurideazor

## 1. Présentation

Le module Graphe de Jurideazor permet de représenter les textes juridiques, leurs articles, leurs différentes versions et les relations entre eux.

Le graphe est construit avec la bibliothèque Python **NetworkX** et exporté aux formats JSON et GraphML.

L'ontologie utilisée est définie dans `data/graph/ontologie.json` (version 1.1).

Le graphe intègre également l'indicateur `divergence_ar_fr`, qui permet de signaler les divergences identifiées entre les éditions arabe et française de certains articles de la loi 90-11.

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

Il intègre également les divergences arabe/français extraites de `docs/ecarts_ar_fr.md`.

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

### Tests de l'ontologie et des règles juridiques

```bash
python src/graph/test_ontologie.py
python -m unittest tests.test_regles tests.test_chaines
```

Ces tests vérifient notamment la cohérence entre l'ontologie JSON et sa documentation, la validité des identifiants des articles et le comportement des règles et des chaînes juridiques.

## 3. Statistiques du graphe

Résultats obtenus lors de la dernière exécution de `build_graph.py`, après l'intégration des versions temporelles provenant de `data/processed/versions.json` et des divergences arabe/français.

### Nœuds par classe

| Classe | Nombre |
|---|---:|
| Texte | 14 |
| Article | 211 |
| Version | 391 |
| Notion | 24 |
| **Total** | **640** |

### Relations par type

| Type de relation | Nombre |
|---|---:|
| contient | 211 |
| a_version | 391 |
| modifie | 35 |
| ajoute | 21 |
| abroge | 7 |
| applique | 4 |
| renvoie_a | 46 |
| concerne | 136 |
| **Total** | **851** |

### Versions temporelles

Le fichier `data/processed/versions.json` contient les informations utilisées pour construire les versions temporelles des articles.

Lors de la dernière exécution :
- 16 versions temporelles ont été ajoutées.
- Le graphe contient 391 nœuds de classe `Version`.
- Les anciennes versions sont conservées.

Chaque version temporelle possède notamment :
- Un identifiant basé sur l'article, la date de début et la langue.
- Une date de début (`date_debut`) et une date de fin (`date_fin`).
- La langue (`fr` ou `ar`).
- La référence du texte source.
- Les informations du Journal officiel (`jo`, `page`).
- Le contenu et le statut de la version.

Exemple d'identifiant :

`loi:90-11/art:12/v:1996-07-10/fr`

### Divergences arabe/français

L'attribut facultatif `divergence_ar_fr` permet d'associer à un article une description de l'écart constaté entre les éditions arabe et française.

Les divergences sont extraites automatiquement du fichier :

`docs/ecarts_ar_fr.md`

Elles ne sont donc pas définies sous forme de liste codée en dur dans le script Python.

Cinq articles de la loi 90-11 possèdent actuellement cet attribut :

| Article | Objet de la divergence |
|---|---|
| Article 18 | Durée de la période d'essai : 6 mois en arabe contre 10 mois en français. |
| Article 99 | Différence dans la tranche des organismes employant entre 151 et 160 travailleurs. |
| Article 101 | Incohérence entre le mot arabe « ثلاث » (3) et le chiffre « (30) ». |
| Article 150 | Durée de la sanction : fourchette de 1 à 3 mois en français contre 3 mois en arabe. |
| Article 157 | Différence de date concernant l'ordonnance 71-74 : 16 novembre contre 8 novembre 1971. |

Ces descriptions permettent de consulter les divergences directement depuis les nœuds Article du graphe JSON.

### Résultat des vérifications effectuées

- Nombre de nœuds : 640
- Nombre de relations : 851
- Versions temporelles ajoutées : 16
- Articles comportant `divergence_ar_fr` : 5
- Avertissements lors de la construction : 0
- Test de l'ontologie : OK
- Tests des règles et des chaînes juridiques : 27/27 OK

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

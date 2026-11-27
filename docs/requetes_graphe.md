# Requêtes sur le graphe Jurideazor

Cette documentation présente les trois requêtes de compétence demandées pour le graphe de connaissances. Elles sont exécutées sur l'export JSON `data/graph/graphe.json`, généré par `src/graph/build_graph.py`.

## Prérequis

- Être à la racine du dépôt.
- Disposer de `data/graph/graphe.json`.
- Le fichier doit correspondre à la dernière version du graphe validée par l'équipe.

Le script `src/graph/requetes.py` utilise uniquement la bibliothèque standard Python : aucune installation supplémentaire n'est nécessaire.

## Exécution

Exécuter les trois requêtes :

```bash
python src/graph/requetes.py
```

Exécuter une seule requête :

```bash
python src/graph/requetes.py --question q1
python src/graph/requetes.py --question q2
python src/graph/requetes.py --question q3
```

Pour utiliser un autre export :

```bash
python src/graph/requetes.py --graph chemin/vers/graphe.json --question all
```

Si l'export est absent, générer d'abord le graphe :

```bash
python src/graph/build_graph.py
```

## Q1 — Quels articles l'ordonnance 97-03 a-t-elle abrogés ?

**Principe :** rechercher les relations dont le type est `abroge` et dont la source est `ord:97-03`. Les cibles de classe `Article` sont les articles abrogés.

**Résultat dans l'export fourni avec le projet :**

- Article 22 — `loi:90-11/art:22`
- Article 23 — `loi:90-11/art:23`
- Article 24 — `loi:90-11/art:24`
- Article 25 — `loi:90-11/art:25`
- Article 26 — `loi:90-11/art:26`

Soit **5 articles** dans cet export.

## Q2 — Quels textes ont modifié l'article 12 de la loi 90-11, et quand ?

**Principe :** rechercher les relations `modifie` dont la cible est `loi:90-11/art:12`. La source peut être un nœud `Texte` ou un nœud `Article` appartenant au texte modificatif. Le script remonte donc à l'identifiant du texte parent lorsque la source est un article.

**Résultat dans l'export fourni avec le projet :**

- Ordonnance 96-21 — article modificatif 2 (`ord:96-21/art:2`)
- Date : **9 juillet 1996** (`1996-07-09`)
- JO : **n° 43/1996**

Soit **1 relation de modification** dans cet export.

## Q3 — Quels articles du chapitre « Durée du travail » sont encore en vigueur ?

**Principe :** sélectionner les nœuds de classe `Article` qui appartiennent à `loi:90-11`, dont le champ `chapitre` vaut `Chapitre III - Durée du travail` et dont le champ `statut` vaut `en vigueur`.

**Résultat dans l'export fourni avec le projet :**

- Article 27 — `loi:90-11/art:27`
- Article 28 — `loi:90-11/art:28`
- Article 29 — `loi:90-11/art:29`
- Article 30 — `loi:90-11/art:30`
- Article 31 — `loi:90-11/art:31`
- Article 32 — `loi:90-11/art:32`

Soit **6 articles** dans cet export.

## Limites et interprétation

- Les résultats ci-dessus décrivent le contenu de l'export `graphe.json` fourni dans le projet au moment de cette implémentation. Ils peuvent évoluer si les données sources et le graphe sont mis à jour.
- Une requête ne peut retourner que les relations et attributs effectivement présents dans le graphe. Une absence de résultat ne prouve donc pas, à elle seule, qu'aucune modification ou abrogation n'a existé dans les textes juridiques.
- Pour la Q2, le résultat est présenté au niveau du texte modificatif, tout en conservant l'article source qui porte la relation `modifie`.
- Pour la Q3, le filtre repose sur les champs `chapitre` et `statut` présents dans les nœuds `Article`. Il ne reconstruit pas le statut juridique à partir du texte intégral.

## Fichiers concernés

- `src/graph/requetes.py` : implémentation des trois requêtes.
- `data/graph/graphe.json` : export JSON lu par le script.
- `data/graph/ontologie.json` : définition des classes et relations du graphe.
- `src/graph/build_graph.py` : génération des exports du graphe.

*IA utilisée : aide à la rédaction et à la vérification du script et de la documentation ; les requêtes ont été exécutées sur l’export du graphe fourni.*

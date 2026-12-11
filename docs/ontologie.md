# Ontologie minimale du graphe de connaissances — Jurideazor

**Semaine 3** · version 1.2 · fichier machine : `data/graph/ontologie.json` (mêmes classes et relations)

L'ontologie décrit **ce que contient le graphe** : les types de nœuds (classes), les liens entre eux (relations) et les identifiants communs. Elle est volontairement **minimale** : chaque classe et chaque relation sert au moins une des questions de compétence (section 5).

## 1. Schéma

```mermaid
classDiagram
    direction LR
    class Texte {
        id : « loi:90-11 »
        type : loi, ordonnance, décret…
        numero, date, jo
        rang : 1 à 5
        lien_source
    }
    class Article {
        id : « loi:90-11/art:12 »
        numero : « 12 », « 12 bis »
        titre, chapitre
        statut : en vigueur, abrogé
        divergence_ar_fr : description de l'écart AR/FR (facultatif)
    }
    class Version {
        id : « loi:90-11/art:12/v:1997/fr »
        langue : fr, ar
        edition : 1990, 1996, 1997, 2022…
        contenu
        source
        relu : oui / non
    }
    class Notion {
        id : « notion:cdd »
        libelle_fr
        libelle_ar
    }

    Texte "1" --> "*" Article : contient
    Article "1" --> "*" Version : a_version
    Article --> Article : modifie, abroge, ajoute, renvoie_a
    Texte --> Article : modifie, abroge, ajoute, applique
    Article --> Notion : concerne
```

Une relation `modifie`, `abroge` ou `ajoute` part de l'**article** du texte modificatif quand on le connaît (ex. ordonnance 96-21, art. 2), sinon du **texte** entier (ex. ordonnance 97-02).

## 2. Classes

| Classe | Ce que c'est | Attributs obligatoires | Attributs facultatifs | Construit depuis |
|---|---|---|---|---|
| **Texte** | Un texte publié au JO (ou la Constitution) | `id`, `type`, `numero`, `date`, `rang` | `jo`, `lien_source`, `titre` | `data/processed/textes.json` (Ikram) |
| **Article** | L'unité que l'on cite (« article 12 de la loi 90-11 ») | `id`, `texte`, `numero`, `statut` | `titre`, `chapitre`, `divergence_ar_fr` | `articles.json`, `constitution.json`, `ordonnance_96_21_ar.json` |
| **Version** | Le contenu d'un article dans une langue et une édition donnée | `id`, `article`, `langue`, `edition`, `contenu`, `relu` | `source` | idem |
| **Notion** | Un concept juridique de la question de l'utilisateur | `id`, `libelle_fr` | `libelle_ar` | liste fermée (section 4) |

**Attribut facultatif de l'Article — `divergence_ar_fr`** : contient une courte description d'un écart documenté entre les éditions arabe et française. Les descriptions sont extraites de `docs/ecarts_ar_fr.md` et associées automatiquement aux articles concernés dans le graphe. Cet attribut est renseigné uniquement lorsqu'un écart documenté existe.

**Rang** (règle d'or du cahier des charges : en cas de contradiction, le rang supérieur l'emporte) :

| Rang | Types |
|---|---|
| 1 | Constitution |
| 2 | Loi, ordonnance, décret législatif, loi de finances |
| 3 | Décret présidentiel, décret exécutif |
| 4 | Arrêté |
| 5 | Circulaire, instruction (« interprétation de l'administration », jamais une règle) |

**Statut d'un article** : `en vigueur` ou `abrogé`. Un article `abrogé` n'est jamais présenté comme actuel.

**Version** : aujourd'hui, une version = une langue + une édition (`fr` / 1997 consolidée WIPO, `ar` / 1990 d'origine, `fr` / 2022 pour la loi 22-16…). Une version arabe avec `relu: false` ne doit pas être citée (remarque de l'enseignant). Les dates de début et de fin de validité de chaque version sont gérées dans le cadre du suivi des versions.

## 3. Relations

| Relation | De → vers | Sens | Attributs | Construite depuis |
|---|---|---|---|---|
| `contient` | Texte → Article | le texte contient l'article | — | articles.json (Rihab) |
| `a_version` | Article → Version | l'article existe dans cette version | — | articles.json (Rihab) |
| `modifie` | Article ou Texte → Article | change le contenu d'un article existant | `date`, `jo` | relations.json (Nada) |
| `ajoute` | Article ou Texte → Article | crée un nouvel article (« 12 bis ») | `date`, `jo` | relations.json (Nada) |
| `abroge` | Article ou Texte → Article ou Texte | supprime un article ou un texte | `date`, `jo` | relations.json (Nada) |
| `applique` | Texte → Article | le texte (décret…) est pris en application de l'article | `date`, `jo` | relations.json (Nada) |
| `renvoie_a` | Article → Article | l'article cite un autre article (« l'article 73 ci-dessus ») | — | extraction (Rihab) |
| `concerne` | Article → Notion | l'article traite de la notion | — | extraction (Rihab) |

Règles de cohérence (vérifiées par `src/graph/verifier_graphe.py`, Ikram) :
1. Chaque relation relie deux nœuds **qui existent**, avec les **classes autorisées** ci-dessus.
2. Chaque article `abrogé` a au moins une relation `abroge` qui arrive sur lui (ou sur son texte).
3. Chaque relation `modifie` / `ajoute` / `abroge` / `applique` a une `date`.
4. Un texte ne modifie ni n'abroge un texte de **rang supérieur**.
5. Pas de relation d'un article vers lui-même.

## 4. Identifiants (communs à tous les fichiers)

| Nœud | Format | Exemples |
|---|---|---|
| Texte | `<type>:<numéro>` | `loi:90-11`, `loi:22-16`, `ord:96-21`, `ord:97-03`, `dl:94-09`, `lf:2015`, `const:2020` |
| Article | `<id texte>/art:<numéro>` | `loi:90-11/art:12`, `loi:90-11/art:12 bis`, `loi:90-11/art:73-4`, `ord:96-21/art:2` |
| Version | `<id article>/v:<édition>/<langue>` | `loi:90-11/art:12/v:1997/fr`, `loi:90-11/art:12/v:1990/ar` |
| Notion | `notion:<mot>` | `notion:cdd`, `notion:preavis` |

Préfixes de type : `const` Constitution · `loi` loi · `ord` ordonnance · `dl` décret législatif · `lf` loi de finances (numéro = année) · `dp` décret présidentiel · `de` décret exécutif · `arr` arrêté · `circ` circulaire.

Correspondance avec le champ `texte` des fichiers d'articles : `"Loi 90-11"` → `loi:90-11` · `"Ordonnance 96-21"` → `ord:96-21` · `"Constitution"` → `const:2020` · `"Loi 22-16"` → **`loi:90-11`** (voir la règle ci-dessous). Le numéro d'article est recopié **tel quel** (`"12 bis"`, `"73-4"`, `"1"` pour « Article 1er »).

**Règle des articles insérés.** Un article ajouté dans un texte (« 12 bis », « 56 bis »…) appartient au texte **modifié**, pas au texte qui l'ajoute. Les articles 56 bis à 56 bis 6, rangés sous `"Loi 22-16"` dans `articles.json`, sont donc `loi:90-11/art:56 bis` … `loi:90-11/art:56 bis 6`, avec une version d'édition 2022 et la relation `loi:22-16/art:2` —ajoute→ `loi:90-11/art:56 bis` (idem pour 12 bis : `ord:96-21/art:3` —ajoute→ `loi:90-11/art:12 bis`).

**Numéro officiel d'une loi de finances.** L'identifiant reste `lf:<année>` (plus lisible), mais le champ `numero` de `textes.json` contient le vrai numéro : loi de finances pour 2015 = loi n° 14-10 du 30 décembre 2014.

**Notions** (liste fermée, extensible) : `cdd`, `cdi`, `periode_essai`, `duree_travail`, `heures_supplementaires`, `travail_nuit`, `repos_hebdomadaire`, `conge_annuel`, `absence`, `salaire`, `snmg`, `preavis`, `demission`, `licenciement`, `compression_effectifs`, `faute_grave`, `reglement_interieur`, `delegue_personnel`, `convention_collective`, `droit_syndical`, `greve`, `hygiene_securite`, `formation`, `sanction_penale`.

## 5. Questions de compétence (validation de l'ontologie)

L'ontologie est validée si le graphe peuplé permet de répondre à ces questions **sans lire le texte**, seulement en suivant les relations.

| # | Question | Chemin dans le graphe |
|---|---|---|
| Q1 | Quels articles l'ordonnance 97-03 a-t-elle abrogés ? | `ord:97-03` ou un de ses articles (`ord:97-03/art:8`) —abroge→ Article |
| Q2 | Quels textes ont modifié l'article 12 de la loi 90-11, et quand ? | Article/Texte —modifie→ `loi:90-11/art:12` (attribut `date`) |
| Q3 | Quels articles du chapitre « Durée du travail » sont encore en vigueur ? | Article (`chapitre`, `statut = en vigueur`) |
| Q4 | Quels décrets appliquent un article de la loi 90-11 ? | Texte —applique→ Article |
| Q5 | Quels articles traitent du préavis ? | Article —concerne→ `notion:preavis` |
| Q6 | Quels articles renvoient à l'article 73 ? | Article —renvoie_a→ `loi:90-11/art:73` |
| Q7 | L'article 87 bis est-il en vigueur ? Sinon, quel texte l'a abrogé ? | `statut` + —abroge→ |
| Q8 | Existe-t-il une version arabe relue de l'article 22 ? | Article —a_version→ Version (`langue = ar`, `relu`) |
| Q9 | Quels articles de la Constitution parlent du droit de grève ? | `const:2020` —contient→ Article —concerne→ `notion:greve` |

Q1 à Q3 sont les 3 requêtes d'exemple demandées par l'enseignant (Hadil).

## 6. Formats des fichiers d'entrée

**`data/processed/textes.json`** (Ikram) — un objet par texte :
```json
[
 {"id": "ord:96-21", "type": "ordonnance", "numero": "96-21", "date": "1996-07-09",
  "jo": "JO n° 43 du 10/07/1996", "rang": 2,
  "titre": "Ordonnance modifiant et complétant la loi n° 90-11 relative aux relations de travail",
  "lien_source": "https://www.joradp.dz/FTP/jo-francais/1996/F1996043.pdf"},
 {"id": "lf:2015", "type": "loi de finances", "numero": "14-10", "date": "2014-12-30",
  "jo": "JO n° 78 du 31/12/2014", "rang": 2, "titre": "Loi de finances pour 2015"}
]
```

**`data/processed/relations.json`** (Nada) — un objet par relation :
```json
[
 {"source": "ord:96-21/art:2", "relation": "modifie", "cible": "loi:90-11/art:12",
  "date": "1996-07-09", "jo": "JO n° 43/1996"},
 {"source": "ord:96-21/art:3", "relation": "ajoute", "cible": "loi:90-11/art:12 bis",
  "date": "1996-07-09", "jo": "JO n° 43/1996"},
  {"source": "ord:97-03/art:8", "relation": "abroge", "cible": "loi:90-11/art:22",
  "date": "1997-01-11", "jo": "JO n° 3/1997"},
 {"source": "loi:22-16/art:2", "relation": "ajoute", "cible": "loi:90-11/art:56 bis",
  "date": "2022-07-20", "jo": "JO n° 49/2022"},
 {"source": "lf:2015/art:90", "relation": "abroge", "cible": "loi:90-11/art:87 bis",
  "date": "2014-12-30", "jo": "JO n° 78/2014"}
]
```

Les articles d'un texte modificatif (ex. `ord:96-21/art:2`) n'ont pas besoin d'exister dans `articles.json` : le graphe crée le nœud Article s'il manque, rattaché à son texte par `contient`.

## 7. Choix et limites

- **Minimale** : pas de classe pour les alinéas, les titres ou les chapitres (attributs de l'article), ni pour les personnes (employeur, travailleur), qui n'aident aucune question de compétence.
- **Langues** : une version française et une version arabe d'un même article sont **deux versions du même nœud Article**, ce qui permet de passer d'une langue à l'autre.
- **Dates de validité** des versions : gérées dans le cadre du suivi des versions ; l'édition (1990, 1997…) indique de quand date le texte.
- **Divergences arabe/français** : les écarts documentés entre les éditions arabe et française de la loi 90-11 sont signalés par l'attribut optionnel `divergence_ar_fr`. Les descriptions sont extraites de `docs/ecarts_ar_fr.md` et associées automatiquement aux articles concernés dans le graphe. Ces divergences sont informatives et ne modifient pas le statut juridique de l'article.
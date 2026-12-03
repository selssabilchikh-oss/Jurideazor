# Raisonnement multi-étapes — Jurideazor

**Semaine 4 · Tâche 2**

Ce document décrit `src/reasoning/chaines.py`, qui orchestre des étapes de raisonnement à partir des données structurées de Jurideazor. Le module n'est pas un moteur de génération juridique : il relie des faits aux preuves présentes dans le graphe et dans l'historique des versions, calcule les durées qui peuvent l'être et expose explicitement les informations manquantes.

## 1. Objectifs et périmètre

Le module couvre deux besoins du projet :

1. Le cas pratique de Karim décrit dans `docs/mission.md` : extraction des faits, consultation des versions applicables, calcul d'ancienneté, recherche des dispositions pertinentes et signalement des limites.
2. Les questions de compétence Q4 à Q9 de `docs/ontologie.md`, qui vérifient que les chemins de relations du graphe permettent de retrouver les informations attendues.

Les données sources sont lues sans être modifiées :

- `data/graph/graphe.json` : nœuds et relations de l'ontologie ;
- `data/processed/versions.json` : intervalles de validité et textes des versions ;
- `src/reasoning/regles.py` : fonction `anciennete` pour le calcul de durée.

Aucun appel réseau, modèle de langage ou paquet externe n'est nécessaire.

## 2. Architecture

| Fonction | Rôle |
|---|---|
| `charger_donnees()` | Charge et contrôle la structure des fichiers JSON. |
| `versions_a_date(article_id, date_reference)` | Sélectionne les versions dont l'intervalle `[date_debut, date_fin[` couvre la date demandée. |
| `question_competence("Q4" ... "Q9")` | Suit le chemin relationnel défini dans l'ontologie et renvoie les preuves trouvées. |
| `chaine_karim()` | Construit les huit étapes du cas-test et calcule l'ancienneté. |
| `executer_tout()` | Lance les six questions de compétence et le cas Karim pour une inspection globale. |

Les résultats sont des dictionnaires Python sérialisables en JSON. Les statuts principaux sont :

- `preuve_trouvee` : au moins une preuve structurée a été trouvée ;
- `relation_absente_du_graphe` : le chemin attendu n'est pas présent ;
- `version_absente_du_corpus` : aucune version applicable n'a été trouvée ;
- `donnees_insuffisantes` : le graphe ne permet pas de répondre ;
- `limites_documentees` : les limites de la réponse sont explicitées.

**Règle de prudence :** une relation absente ne prouve pas qu'une règle juridique n'existe pas. De même, un article candidat ne suffit pas à établir toutes les conséquences juridiques d'un cas.

## 3. Cas pratique de Karim

### 3.1 Faits utilisés

Les faits sont ceux de `docs/mission.md` :

- embauche déclarée le 1er mars 1995 ;
- CDD initial déclaré de six mois ;
- poste décrit comme permanent ;
- plusieurs renouvellements sans interruption ;
- rupture déclarée le 1er juillet 1998 ;
- absence déclarée de préavis et de motif écrit.

Le module traite ces éléments comme des faits fournis dans l'énoncé, pas comme des faits vérifiés indépendamment.

### 3.2 Étapes exécutées

| Étape | Traitement | Preuve / limite |
|---|---|---|
| 1 | Extraction des faits | Les dates, le type de contrat, le poste et les circonstances déclarées sont structurés dans le résultat. |
| 2 | Règle du CDD à la date d'embauche | Recherche de l'article 12 dans `versions.json` au 01/03/1995. Les éditions française et arabe originales sont retrouvées, avec une fin de validité au 09/07/1996. |
| 3 | CDD irrégulier / requalification | L'article 14 est identifié dans le graphe. Sa version arabe de l'édition 1990 est disponible ; le graphe ne fournit pas d'intervalle de validité détaillé pour cette version. |
| 4 | Ancienneté | Calcul par `regles.anciennete` : **3 ans, 4 mois et 0 jour** entre le 01/03/1995 et le 01/07/1998. |
| 5 | Délai-congé | L'article 73-5 est identifié. Il renvoie la durée minimale aux accords ou conventions collectifs. Ces accords ne sont pas fournis dans le corpus : aucun nombre de jours ou de mois n'est inventé. |
| 6 | Garanties liées à la rupture | Les articles 73-2 à 73-6 sont proposés comme dispositions à examiner, avec leurs versions disponibles. La qualification disciplinaire de la rupture n'est pas précisée dans les faits ; leur application ne peut donc pas être présumée. |
| 7 | Comparaison temporelle | L'article 12 est comparé à la date d'embauche et à la date de rupture à partir des intervalles de `versions.json`. |
| 8 | Limites et citations | Les preuves, les sources et les lacunes sont restituées séparément. |

### 3.3 Pourquoi la réponse reste partielle

Le corpus permet de retrouver des dispositions importantes et de calculer exactement l'ancienneté. Il ne contient toutefois pas les accords ou conventions collectifs nécessaires pour fixer le délai-congé minimal visé par l'article 73-5. Les faits ne précisent pas non plus si la rupture est disciplinaire. Enfin, le graphe et les versions disponibles ne suffisent pas à établir seuls toutes les conséquences d'une succession de CDD.

Le module ne conclut donc pas automatiquement que Karim a droit à une durée précise de préavis, à une indemnité chiffrée ou à une requalification sur la seule base du poste permanent. Ces conclusions exigent une analyse juridique complète et des sources supplémentaires. Cette retenue est volontaire : elle évite de transformer une hypothèse en règle de droit.

### 3.4 Gestion des versions

La sélection prioritaire utilise `date_debut` et `date_fin` de `versions.json`, en conservant séparément les langues. Pour un article absent de ce registre mais présent dans le graphe, le module peut exposer les nœuds `Version` dont l'année d'édition n'est pas postérieure à la date demandée. Cette seconde méthode est signalée par `edition_du_graphe_sans_intervalle_de_validite` : elle ne prétend pas connaître les dates exactes de validité.

## 4. Validation des questions de compétence Q4 à Q9

Les questions sont exécutées en suivant les chemins de `docs/ontologie.md` :

| Question | Chemin | Résultat sur le graphe fourni |
|---|---|---|
| Q4 | Texte —`applique`→ Article | 4 relations trouvées vers des articles de la loi 90-11. |
| Q5 | Article —`concerne`→ `notion:preavis` | 6 articles trouvés : 20, 68, 73, 73-5, 73-6 et 120. |
| Q6 | Article —`renvoie_a`→ article 73 | 2 articles trouvés : 73-2 et 73-4. |
| Q7 | Statut de l'article 87 bis + relation entrante `abroge` | L'article est marqué `abrogé` ; la relation pointe vers `lf:2015/art:90`, datée du 30/12/2014, JO n° 78/2014. |
| Q8 | Article 22 —`a_version`→ Version arabe relue | Une version arabe relue est trouvée : édition 1990. |
| Q9 | Constitution —`contient`→ Article —`concerne`→ `notion:greve` | **Échec du chemin ontologique :** la relation `concerne` vers `notion:greve` manque pour les articles constitutionnels. |

### Point à corriger dans le graphe : Q9

Le diagnostic complémentaire par contenu repère `const:2020/art:70`, dont la version française contient explicitement l'expression « droit de grève ». Cependant, le chemin relationnel demandé par l'ontologie n'est pas validé : la relation `const:2020/art:70` —`concerne`→ `notion:greve` doit être ajoutée au graphe puis les vérificateurs du graphe doivent être relancés. Le module ne modifie pas le graphe automatiquement, car sa construction relève de la tâche dédiée au graphe.

## 5. Exécution

Depuis la racine du dépôt :

```bash
# Exécuter les six questions de compétence et le cas Karim
python -m src.reasoning.chaines

# Exécuter uniquement les tests de raisonnement
python -m unittest tests.test_chaines -v

# Exécuter les tests des règles et du raisonnement
python -m unittest tests.test_regles tests.test_chaines -v
```

Pour appeler une fonction depuis un autre module :

```python
from src.reasoning.chaines import chaine_karim, question_competence

resultat_karim = chaine_karim()
resultat_q5 = question_competence("Q5")
```

## 6. Tests et critères de validation

`tests/test_chaines.py` vérifie :

- les résultats attendus des chemins Q4 à Q8 ;
- le signalement explicite de la relation manquante pour Q9 et le repérage complémentaire de l'article 70 ;
- le rejet d'un identifiant de question inconnu ;
- les intervalles de validité de l'article 12 en 1995 et en 1998 ;
- le calcul de l'ancienneté de Karim ;
- la présence de limites plutôt qu'une conclusion juridique inventée.

La suite combinée avec `tests/test_regles.py` passe avec **23 tests réussis** sur le ZIP utilisé pour cette implémentation.

## 7. Limites connues et suites nécessaires

1. Ajouter au graphe la relation `concerne` entre l'article 70 de la Constitution et `notion:greve`, puis revalider Q9.
2. Compléter `versions.json` avec les intervalles de validité manquants pour les articles utilisés dans le cas Karim, notamment l'article 14.
3. Ajouter les conventions ou accords collectifs pertinents si le projet veut calculer une durée minimale chiffrée de délai-congé.
4. Documenter la qualification exacte de la rupture avant de sélectionner les dispositions procédurales applicables.
5. Garder les sorties de raisonnement liées aux identifiants d'articles, aux dates, aux versions et aux JO afin que chaque affirmation soit vérifiable.

**Conclusion :** la chaîne de raisonnement est implémentée et testée sur le corpus fourni. Les lacunes détectées (notamment Q9 et les accords collectifs absents) sont documentées comme telles ; elles ne sont pas masquées par des réponses supposées.

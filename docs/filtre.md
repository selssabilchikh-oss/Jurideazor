# Filtre des textes relevant du droit du travail

**Projet :** HexaMinds, Jurideazor  
**Semaine :** 3  
**Branche de travail :** `feature/filtre`

## 1. Objectif

Identifier, à partir du **titre uniquement**, si un texte juridique relève du périmètre du droit du travail. Le filtre est lexical et sert de première sélection avant les étapes de recherche ; il ne remplace pas une analyse juridique du contenu complet.

## 2. Implémentation

Le code se trouve dans `src/filter/filtre_travail.py`.

- `normaliser_titre(titre)` met le titre en minuscules, supprime les accents et réduit les espaces.
- `est_droit_du_travail(titre)` renvoie `True` si le titre contient au moins un mot-clé lié au travail.
- `filtrer_textes(textes)` conserve les dictionnaires dont le titre est classé dans le périmètre.

### 2.1 Mots-clés positifs

Le filtre recherche notamment les expressions suivantes :

- travail, travailleur(s), travailleuse(s), relations de travail, droit du travail ;
- conflits collectifs ou individuels de travail, inspection du travail, grève ;
- syndical, syndicat(s), salarié(s), salaire(s), rémunération(s) ;
- emploi, apprentissage, formation professionnelle ;
- allocation chômage, chômage, contrat de travail, effectifs par emploi.

### 2.2 Exclusions prioritaires

Les exclusions sont vérifiées **avant** les mots-clés positifs. Un titre est rejeté s'il contient notamment :

- nomination, nommant, nommé ou rectificatif ;
- avis ou décision ;
- commission(s) administrative(s) paritaire(s) ou fonctionnaire(s) ;
- statut de la magistrature ;
- syndic-administrateur judiciaire.

Cette priorité évite de retenir certains textes administratifs ou individuels qui ne relèvent pas du périmètre retenu, même s'ils contiennent un terme proche du vocabulaire du travail.

## 3. Évaluation

### 3.1 Échantillon de développement : `filtre_echantillon.json`

Le jeu `eval/filtre_echantillon.json` contient 20 titres annotés manuellement : 10 « oui » et 10 « non ». Ces exemples ont servi à construire les mots-clés et les exclusions du filtre. Le résultat ci-dessous est donc un résultat sur l'échantillon de développement, et non une mesure indépendante de généralisation.

Commande :

```bash
python eval/evaluate_filtre.py
```

| Mesure | Résultat |
|---|---:|
| Vrais positifs (TP) | 10 |
| Faux positifs (FP) | 0 |
| Vrais négatifs (TN) | 10 |
| Faux négatifs (FN) | 0 |
| Précision | 100 % |
| Rappel (Recall) | 100 % |
| F1-score | 100 % |
| Accuracy | 100 % |

Les 20 exemples de développement sont correctement classés. Ce résultat doit être interprété avec prudence puisque les règles ont été élaborées à partir de ce même échantillon.

### 3.2 Test sur de nouveaux titres : `filtre_test.json`

Pour mesurer le comportement sur des données distinctes, 20 nouveaux titres ont été relevés dans le sommaire du **Journal officiel n° 77 du 4 novembre 2026**. Les annotations « oui » / « non » ont été fixées avant l'exécution du filtre. Les règles n'ont pas été ajustées à partir de ces résultats.

Source des titres : [PDF officiel du JO n° 77/2026](https://www.joradp.dz/FTP/jo-francais/2026/F2026077.pdf), sommaire, pages 2 à 4.

Commande :

```bash
python eval/evaluate_filtre.py eval/filtre_test.json
```

Le script accepte un chemin de fichier en argument. Sans argument, il utilise `eval/filtre_echantillon.json`. Pour un fichier autre que l'échantillon par défaut, le résultat est écrit dans un fichier portant le suffixe `_evaluation.json` (par exemple `filtre_test_evaluation.json`).

Résultat obtenu sur les 20 nouveaux titres :

| Mesure | Résultat |
|---|---:|
| Vrais positifs (TP) | 1 |
| Faux positifs (FP) | 0 |
| Vrais négatifs (TN) | 18 |
| Faux négatifs (FN) | 1 |
| Précision | 100 % |
| Rappel (Recall) | 50 % |
| F1-score | 66,67 % |
| Accuracy | 95 % |

**Erreur observée :** le titre `jo77_20` est annoté « oui » mais prédit « non » :

> Arrêté interministériel du 18 Rabie El Aouel 1448 correspondant au 31 août 2026 fixant le nombre de postes supérieurs des ouvriers professionnels, des conducteurs d’automobiles et des appariteurs au titre de l’administration centrale du ministère de l’économie de la connaissance, des sart-up et des micro-entreprises.

Le filtre ne détecte pas ce titre car il ne contient aucun des mots-clés positifs actuellement définis. Cette erreur est conservée dans le résultat du test ; les règles n'ont pas été enrichies à partir de ce titre.

Le détail des prédictions est enregistré dans `eval/filtre_test_evaluation.json`.


### 3.3 Texte pertinent manqué — faux négatif `jo77_20`

Le test externe contient un faux négatif : `jo77_20` est annoté « oui » (texte pertinent pour le droit du travail), mais le filtre prédit « non ».

Le titre concerne la fixation du nombre de postes supérieurs des ouvriers professionnels, des conducteurs d'automobiles et des appariteurs au sein de l'administration centrale. Or, le filtre examine uniquement le titre et ne recherche que les expressions de `MOTS_CLES_TRAVAIL` définies dans `src/filter/filtre_travail.py`. Le titre ne contient aucun des mots-clés positifs reconnus par ces règles (notamment « travail », « travailleur », « salarié », « emploi », « formation professionnelle », « apprentissage », « chômage » ou « effectifs par emploi »). Les expressions « postes supérieurs », « ouvriers professionnels », « conducteurs d'automobiles » et « appariteurs » ne sont pas couvertes par le vocabulaire actuel.

Le filtre ne lit donc pas le corps de l'arrêté et ne peut pas déduire, à partir du seul titre, le lien professionnel de ces catégories de postes. C'est une limite du choix d'une présélection lexicale fondée sur le titre, et non une preuve que le texte est juridiquement hors sujet.

**Décision méthodologique :** le mot-clé n'a pas été ajouté à partir de ce seul cas de test. `jo77_20` reste documenté comme faux négatif afin d'éviter d'ajuster les règles sur le jeu de test puis de mesurer la performance sur ce même jeu (fuite de données).

## 4. Périmètre retenu et cas limites

Le périmètre appliqué est celui retenu pour ce filtre lexical, à partir du titre :

- Le titre f_10 (« statut particulier des travailleurs de l'éducation ») est classé « oui » : les travailleurs d'un secteur peuvent être retenus par le filtre.
- Les fonctionnaires sont exclus dans certains cas, comme f_19, conformément à l'exclusion explicitement définie dans les règles du filtre. Cette exclusion est à distinguer du cas f_10.
- L'article 3 de la loi n° 90-11 relative aux relations de travail exclut les fonctionnaires du champ d'application de cette loi. Le filtre reste toutefois une présélection lexicale à partir du titre : il ne tranche pas à lui seul la qualification juridique complète d'un texte.
- Le test externe montre une limite supplémentaire : le titre relatif aux postes supérieurs des ouvriers professionnels (jo77_20) est manqué.

## 5. Limites

- L'échantillon de développement ne contient que 20 titres et a servi à élaborer les règles ; son score de 100 % ne constitue pas une validation indépendante.
- Le test externe ne contient que 20 titres et sa répartition est déséquilibrée (2 « oui », 18 « non »). Les métriques doivent être lues en tenant compte de cette composition.
- La décision repose uniquement sur le titre. Un titre vague ou inhabituel peut ne contenir aucun mot-clé pertinent.
- Les exclusions sont volontairement conservatrices : certains textes administratifs liés indirectement au travail peuvent être rejetés.
- Les mots-clés peuvent être enrichis après analyse d'autres données de calibration, mais les titres du jeu de test ne doivent pas servir à ajuster les règles puis à mesurer la performance sur ce même jeu.

Le filtre doit donc être considéré comme une première étape de tri, et non comme une classification juridique définitive.

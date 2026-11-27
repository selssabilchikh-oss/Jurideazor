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

- travail, travailleur(s), relations de travail, droit du travail ;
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

Le jeu `eval/filtre_echantillon.json` contient 20 titres annotés manuellement : 10 « oui » et 10 « non ». L'évaluation est reproductible avec :

```bash
python eval/evaluate_filtre.py
```

Le script écrit le détail des prédictions dans `eval/filtre_evaluation.json`.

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

Aucune erreur n'est observée sur les 20 exemples fournis.

## 4. Limites

- L'évaluation repose sur seulement 20 titres ; le résultat de 100 % ne garantit pas la même performance sur l'ensemble du Journal officiel.
- La décision repose uniquement sur le titre. Un titre vague ou inhabituel peut ne contenir aucun mot-clé pertinent.
- Les exclusions sont volontairement conservatrices : certains textes administratifs liés indirectement au travail peuvent être rejetés.
- Les mots-clés doivent être enrichis au fur et à mesure que de nouveaux faux positifs et faux négatifs sont identifiés.

Le filtre doit donc être considéré comme une première étape de tri, et non comme une classification juridique définitive.

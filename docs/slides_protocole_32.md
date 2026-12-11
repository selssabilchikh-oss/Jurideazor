# Support de présentation — protocole d'évaluation (32 questions)

Contenu prêt à transférer dans les diapositives de présentation. Les chiffres de la comparaison des réponses restent à compléter après réception et vérification des sorties réelles.

## Diapositive 1 — Pourquoi évaluer Jurideazor ?

- Mesurer la qualité des réponses sur le jeu complet de 32 questions.
- Vérifier l'apport du corpus juridique, des versions temporelles et du contrôle des citations.
- Comparer le système complet à un LLM seul, sans documents.

**Message clé :** l'objectif n'est pas seulement de vérifier que le modèle répond, mais qu'il répond avec les bonnes dispositions et refuse lorsqu'il ne trouve pas de règle dans le corpus.

## Diapositive 2 — Jeu de test

- 32 questions : Q01 à Q32.
- 28 questions dans le périmètre du corpus.
- 4 questions hors corpus.
- Questions en français et en arabe, plusieurs niveaux de difficulté.
- Références attendues et dates des faits annotées dans `eval/questions.json`.

## Diapositive 3 — Deux configurations comparées

**Jurideazor**
- Recherche dans le corpus.
- Sélection de la version applicable.
- Prise en compte des abrogations.
- Génération et vérification des citations.

**LLM seul**
- Même question.
- Même modèle : `openai/gpt-oss-120b`.
- Température 0.
- Aucun document juridique fourni.

## Diapositive 4 — Déroulement expérimental

1. Charger les 32 questions annotées.
2. Exécuter Jurideazor et le LLM seul sur chaque question.
3. Conserver réponses, citations, refus, versions, erreurs et nombre d'appels.
4. Utiliser les caches pour reprendre une exécution sans refaire les appels déjà terminés.
5. Corriger les réponses avec les critères juridiques et présenter les résultats avec leurs dénominateurs.

Commande : `python eval/run_all.py`.

## Diapositive 5 — Indicateurs évalués

- Justesse des réponses : correctes / corrigées.
- Citations : références correctes et citations inattendues.
- Respect de la date : bonne version et prise en compte des abrogations.
- Refus : bonnes réponses aux 4 questions hors corpus et refus à tort parmi les 28 questions dans le corpus.
- Exécution : questions terminées, erreurs techniques et appels LLM.

## Diapositive 6 — Résultats de la recherche (déjà disponibles)

| Méthode | Hit@5 | MRR | Recall@5 | Hors corpus refusées | Refus à tort |
|---|---:|---:|---:|---:|---:|
| BM25 | 82 % | 0,66 | 77 % | 100 % | 14 % |
| Sémantique | 96 % | 0,85 | 89 % | 50 % | 0 % |

**Attention :** ces chiffres mesurent la recherche documentaire, pas la justesse des réponses finales.

## Diapositive 7 — Résultats de l'exécution sur 32 questions

**Exécution (11/12/2026)**

- Jurideazor : **32/32** questions exécutées.
- LLM seul : **32/32** questions exécutées.
- Aucun quota atteint.
- Appels LLM : 5 pour Jurideazor, 5 pour le LLM seul (le reste provient du cache).

**Indicateurs automatiques de Jurideazor**

- Citations correctes : **35/44**.
- Rappel des citations : **79,55 %** ; précision : **62,5 %**.
- Refus corrects hors corpus : **3/4** ; refus à tort : **0/28**.
- Versions datées : **4/5** contrôles automatiques corrects ; Q31 reste à vérifier.

**Zoom Q31 :** l'art. 22 version 1990 fixe 44 h/semaine en 1995 ; 20 % de 44 h = 8,8 h. Jurideazor donne le taux de 20 % mais omet la citation de l'art. 22. Le JO 1990 confirme le plafond général de 20 % ; l'ordonnance 96-21 ajoute ensuite des dérogations sans remplacer ce plafond. Pour 1995, 20 % de 44 h = **8,8 h/semaine**. Jurideazor omet la citation de l'art. 22. Le contrôle automatique reste à vérifier car l'historique de l'art. 31 manque dans `versions.json`. Le LLM seul annonce 10 h et 48 h au total, chiffres non étayés.

**Précaution :** ces chiffres ne mesurent pas la justesse juridique globale des réponses. Le JSON ne contient pas de correction humaine complète des 32 réponses ; ne pas annoncer de taux de réponses correctes sans cette correction.

## Diapositive 8 — Limites et conclusion

- 32 questions ne couvrent pas tous les cas du droit du travail.
- Une erreur de recherche peut affecter toute la réponse.
- Le score automatique ne remplace pas la correction juridique.
- Les résultats de recherche et de génération doivent rester séparés.
- Jurideazor doit être évalué sur la justesse, la temporalité, les citations et le refus, pas uniquement sur la fluidité du texte.

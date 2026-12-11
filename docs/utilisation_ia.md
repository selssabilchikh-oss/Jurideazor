# Utilisation des outils d'intelligence artificielle

Ce document recense les outils d'IA utilisés pendant le développement de Jurideazor et les tâches auxquelles ils ont contribué. Chaque membre doit vérifier et compléter sa propre ligne : ce tableau ne suppose pas que tous les membres ont utilisé les mêmes outils.

## Déclarations individuelles

| Membre | Outil d'IA | Tâches concernées | Nature de l'utilisation |
|---|---|---|---|
| Hadil | ChatGPT (OpenAI) | Compréhension du code Python, explication et débogage des erreurs, aide à la préparation des scripts d'évaluation, analyse des erreurs Groq (429/413), aide à la rédaction de la documentation et du protocole | Assistance au développement et à la compréhension ; les modifications sont vérifiées dans le dépôt et les tests |
| Hadil | Groq API — `openai/gpt-oss-120b` | Exécution du modèle comparatif « LLM seul » dans les évaluations ; le même modèle est également utilisé par le pipeline de réponse Jurideazor | Modèle testé dans le cadre de l'évaluation, sans documents juridiques pour la baseline LLM seul |
| Selssabil | Claude (Anthropic) | Revue des PR, aide au débogage et aux commandes Git, rédaction des messages d'équipe et du rapport, pré-correction de la grille d'évaluation (relue et validée) | Assistance ; décisions, revues et corrections finales faites par Selssabil |
| Ikram | ChatGPT (OpenAI) | Génération et correction de code Python, débogage, création et correction de tests, travail sur le graphe juridique et les versions des articles, amélioration des requêtes RAG et des prompts, comparaison des réponses du système avec celles du LLM seul | Assistance au développement et à l'évaluation |
| Nada | ChatGPT (OpenAI) | Pré-correction de la grille d'évaluation (relue et validée) | Assistance ; contenu relu et validé par Nada |
| Rihab | ChatGPT (OpenAI) | Compréhension et débogage de code Python, analyse d'erreurs, structuration et relecture de la documentation, préparation de l'analyse des résultats de l'évaluation | Assistance ; choix techniques, vérifications et validation finale des modifications réalisés par Rihab |
| Oum Keltoum | ChatGPT (OpenAI) | Développement et amélioration de Jurideazor : débogage et correction de code Python, analyse et tests du système RAG, amélioration des prompts et du cache, préparation et interprétation des résultats d'évaluation, vérification des réponses et de leurs références aux articles de loi, rédaction et mise à jour de la documentation, résolution de problèmes d'environnement Python, dépendances et Git, tests après clonage propre du dépôt | Assistance au développement, aux tests et à la documentation |

## Distinction entre assistance IA et outils techniques

Les outils suivants sont des outils de développement ou d'exécution ; ils ne sont pas déclarés comme des assistants d'IA dans le tableau ci-dessus :

- Python : exécution des scripts, préparation des données et tests.
- Git et GitHub : gestion des versions, branches, commits et Pull Requests.
- GitHub Codespaces : environnement de développement.
- GitHub Actions : automatisation de certaines exécutions et vérifications.
- Groq : fournisseur de l'API qui héberge le modèle indiqué dans la déclaration de Hadil.

## Précautions

- Les réponses générées par une IA ne sont pas considérées comme des sources juridiques.
- Les textes et références juridiques sont vérifiés à partir du corpus et des sources officielles disponibles dans le projet.
- Le code proposé avec une assistance IA est relu et testé avant validation.
- Aucune clé API, aucun mot de passe ni aucun fichier `.env` ne doit être transmis à un assistant IA ou ajouté au dépôt.
- Les résultats d'évaluation doivent provenir des fichiers de sortie réellement produits ; aucune valeur ne doit être estimée ou inventée.

## Informations à compléter par chaque membre

Chaque membre envoie à Selssabil une déclaration courte sous la forme :

> **Outil utilisé :** nom exact de l'outil  
> **Tâche :** ce que l'outil a aidé à réaliser  
> **Utilisation :** assistance à la rédaction, au code, à la recherche, à l'évaluation, etc.

Les lignes des autres membres restent volontairement à confirmer par elles-mêmes.

# Jurideazor

Assistant juridique algérien basé sur l'intelligence artificielle.

Jurideazor est un assistant basé sur la génération augmentée par récupération (RAG), consacré au droit du travail algérien. Il utilise des textes juridiques, leurs versions historiques, un graphe de connaissances et des règles de raisonnement pour fournir des réponses accompagnées de références juridiques.

## 1. Prérequis

- Python 3.10 ou une version ultérieure
- Git
- Une clé API Groq pour générer des réponses à l'aide d'un LLM
- Tesseract OCR pour le traitement des PDF numérisés

## 2. Installation

Cloner le dépôt :

```powershell
git clone https://github.com/selssabilchikh-oss/Jurideazor.git
cd Jurideazor
```

Créer et activer un environnement virtuel :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Premier lancement :** lors de la première recherche sémantique ou de la première question libre, le modèle `bge-m3` (environ 2,27 Go) est téléchargé automatiquement. Ce téléchargement n'est nécessaire qu'une seule fois. Les avertissements Hugging Face concernant `HF_TOKEN` et les liens symboliques (`symlinks`) sont normaux et n'empêchent pas nécessairement le fonctionnement du projet.

## 3. Configuration de l'environnement

Créer un fichier `.env` à la racine du projet :

```env
GROQ_API_KEY=your_groq_api_key_here
```

Remplacer la valeur d'exemple par votre propre clé API Groq.

**Sécurité :** Ne jamais publier ni partager le fichier `.env` ou votre clé API. Le fichier `.env` est exclu du dépôt grâce à `.gitignore`.

## 4. Collecte des données

Télécharger les deux derniers numéros en français du Journal officiel :

```powershell
python src/collect/download_jo.py
```

Télécharger les trois derniers numéros :

```powershell
python src/collect/download_jo.py --nombre 3
```

Télécharger des numéros spécifiques :

```powershell
python src/collect/download_jo.py --annee 2026 --numeros 82 83 --langue fr
```

Langues disponibles : `fr` et `ar`.

Les PDF téléchargés sont enregistrés dans `data/raw/pdf/`. Les métadonnées de collecte sont enregistrées dans `data/processed/jo_metadata.json`.

Les PDF déjà téléchargés sont ignorés lors des exécutions suivantes.

## 5. Extraction des PDF et OCR

Extraire le texte des PDF collectés :

```powershell
python src/collect/extract_text.py
```

Les fichiers texte extraits sont enregistrés dans `data/raw/txt/`. Les métadonnées d'extraction sont enregistrées dans `data/processed/jo_extraction.json`.

Pour les pages PDF numérisées, utiliser le script OCR :

```powershell
python src/collect/ocr.py <pdf> <first_page> <last_page> --lang fra --out <output_file>
```

Exemple :

```powershell
python src/collect/ocr.py data/raw/pdf/F1996043.pdf 1 5 --lang fra --out data/raw/txt/ocr_output.txt
```

Tesseract OCR doit être installé et configuré pour effectuer le traitement OCR.

## 6. Préparation des textes juridiques

Les scripts de préparation des textes juridiques se trouvent dans `src/parse/`.

Nettoyer le texte original de la loi 90-11 :

```powershell
python src/parse/clean_loi.py
```

Découper les textes juridiques préparés en articles :

```powershell
python src/parse/split_articles.py
```

Ces scripts génèrent ou mettent à jour des fichiers dans `data/processed/`, notamment `articles.json`.

Exécuter ces scripts de préparation uniquement lorsque les fichiers d'entrée sont disponibles et lorsque vous souhaitez reconstruire les données traitées correspondantes.

## 7. Graphe de connaissances

Construire le graphe de connaissances juridiques :

```powershell
python src/graph/build_graph.py
```

Fichiers générés :

- `data/graph/graphe.json`
- `data/graph/graphe.graphml`

Exécuter les trois requêtes du graphe :

```powershell
python src/graph/requetes.py
```

Exécuter une seule requête :

```powershell
python src/graph/requetes.py --question q1
python src/graph/requetes.py --question q2
python src/graph/requetes.py --question q3
```

Les requêtes du graphe nécessitent la présence du fichier `data/graph/graphe.json`.

## 8. Évaluation de la recherche

Évaluer la recherche BM25 et la recherche sémantique :

```powershell
python eval/run_eval.py
```

Exécuter uniquement BM25 :

```powershell
python eval/run_eval.py bm25
```

Exécuter uniquement la recherche sémantique :

```powershell
python eval/run_eval.py semantic
```

L'évaluation utilise le fichier `eval/questions.json`.

Les résultats sont enregistrés dans :

- `docs/recherche_resultats.md`
- `eval/resultats/bm25.json`
- `eval/resultats/semantic.json`

## 9. Assistant RAG

Exécuter la question par défaut concernant Karim :

```powershell
python -m src.rag.repondre
```

Exécuter une question d'évaluation spécifique :

```powershell
python -m src.rag.repondre KARIM
python -m src.rag.repondre CQ4
python -m src.rag.repondre CQ5
python -m src.rag.repondre CQ6
python -m src.rag.repondre CQ7
python -m src.rag.repondre CQ8
python -m src.rag.repondre CQ9
python -m src.rag.repondre Q21
python -m src.rag.repondre Q25
python -m src.rag.repondre Q28
```

Identifiants disponibles :

`KARIM`, `CQ4`, `CQ5`, `CQ6`, `CQ7`, `CQ8`, `CQ9`, `Q21`, `Q25`, `Q28`.

Forcer une nouvelle génération au lieu d'utiliser le cache :

```powershell
python -m src.rag.repondre KARIM --force
```

Si la réponse est présente dans le cache, aucun appel au LLM n'est effectué. En cas d'absence dans le cache ou de génération forcée, un appel à l'API Groq est effectué.

## 10. Comparaison avec le LLM seul

Exécuter le LLM sans utiliser le pipeline RAG :

```powershell
python -m src.rag.llm_seul
```

Arguments facultatifs :

```powershell
python -m src.rag.llm_seul --model MODEL --question-file FILE --out FILE
```

Ce script effectue un appel direct à l'API Groq à chaque exécution.

## 11. Trace de raisonnement

Générer la trace de raisonnement concernant Karim :

```powershell
python -m src.rag.trace
```

La trace est enregistrée dans `docs/trace_karim.md`. Ce script lit les données de raisonnement et du cache déjà disponibles ; il ne fait aucun appel au LLM.

## 12. Tests

Exécuter l'ensemble des tests :

```powershell
python -m unittest discover -s tests -v
```

Exécuter uniquement les tests du RAG :

```powershell
python -m unittest tests.test_repondre -v
```
## 13. Interface web

L'interface web est développée avec FastAPI (sans étape de build). Depuis la racine du dépôt :

```powershell
uvicorn app.api:app --reload
```

Ouvrir ensuite http://localhost:8000. L'interface comporte six pages :

- **Assistant juridique** : questions d'évaluation (Karim, CQ4–CQ9, Q21, Q25, Q28) avec la trace du raisonnement et les articles cités dans leur version datée.
- **Versions historiques** : frise des versions datées et version en vigueur à une date donnée.
- **Code du travail** : navigation par titre et chapitre, texte français et arabe côte à côte, relations du graphe pour chaque article.
- **Comparaison AR / FR** : les 5 écarts constatés, lus depuis `docs/ecarts_ar_fr.md`.
- **Graphe juridique** : voisinage interactif de n'importe quel nœud de `data/graph/graphe.json`.
- **Qualité du système** : résultats de la recherche (`eval/resultats/`) et de l'évaluation du raisonnement (`eval/resultats/correction_raisonnement.json`, rempli après la correction).

L'interface permet de poser des questions libres en plus des questions d'évaluation. L'utilisateur peut formuler une question sur le droit du travail algérien. Le système recherche les articles pertinents dans le corpus, tient compte des versions applicables à la date demandée et vérifie les citations de la réponse.

Si aucun article pertinent n'est trouvé dans le corpus, le système refuse de répondre et indique : « Je ne trouve pas de règle dans le corpus. »


Pour lancer l'application depuis la racine du dépôt, exécuter :

```powershell
uvicorn app.api:app --reload
```

Ouvrir ensuite l'adresse suivante dans le navigateur :

http://localhost:8000

## 14. Structure du projet

```text
Jurideazor/
├── app/
│   ├── api.py
│   └── static/
│       ├── app.js
│       ├── index.html
│       └── style.css
├── data/
│   ├── raw/          # PDF téléchargés et textes extraits
│   ├── processed/    # Articles juridiques, versions et métadonnées
│   └── graph/        # Exports du graphe de connaissances
├── docs/             # Documentation et rapports du projet
├── eval/             # Questions et scripts d'évaluation
├── src/
│   ├── collect/      # Collecte et extraction du Journal officiel
│   ├── filter/       # Filtrage des documents
│   ├── graph/        # Construction et requêtes du graphe de connaissances
│   ├── parse/        # Préparation des textes juridiques
│   ├── rag/          # Pipelines RAG et LLM seul
│   ├── reasoning/    # Règles et chaînes de raisonnement juridique
│   └── search/       # Recherche BM25 et recherche sémantique
├── tests/            # Tests automatisés
├── requirements.txt
└── README.md
```

## 15. Appels à l'API du LLM

Les scripts qui appellent directement Groq sont :

- `src/rag/repondre.py` : un appel pour chaque nouvelle génération de réponse ; aucun appel lorsque la réponse est présente dans le cache.
- `src/rag/llm_seul.py` : un appel à chaque exécution.

Consulter `docs/appels_llm.md` pour plus de détails.

### Vérification de la collecte

Le processus de collecte a été testé avec des numéros récents de l'année 2026 du Journal officiel en français.

- Les fichiers `F2026082.pdf` et `F2026083.pdf` ont été téléchargés.
- Le script de collecte a été exécuté une seconde fois avec les mêmes paramètres.
- Les deux fichiers déjà présents ont été ignorés, ce qui confirme que les exécutions répétées ne téléchargent pas de PDF en double.
- Au moment du test, le fichier `data/processed/jo_metadata.json` contenait 20 entrées correspondant à des numéros du Journal officiel.

## 16. Limites

- Jurideazor est un outil d'information juridique et ne remplace pas les conseils d'un avocat ou d'un professionnel du droit.
- Le corpus est limité à la loi 90-11 et à ses textes modificatifs, ainsi qu'à la Constitution de 2020.
- Certaines versions arabes des textes n'ont pas encore été relues manuellement. Elles sont signalées dans les données du projet.

## 17. Usage de l'IA

L'intelligence artificielle a été utilisée pour assister le développement du projet, notamment pour la génération de réponses, l'aide à la programmation et certaines tâches de rédaction et de documentation.
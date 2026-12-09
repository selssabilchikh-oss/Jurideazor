# Jurideazor

AI-powered Algerian Labor Law Assistant.

Jurideazor is a RAG-based assistant for Algerian labor law. It uses legal texts, historical versions, a knowledge graph and reasoning rules to provide answers with legal references.

## 1. Requirements

- Python 3.10 or newer
- Git
- A Groq API key for LLM-based answers
- Tesseract OCR for scanned PDF processing

## 2. Installation

Clone the repository:

```powershell
git clone https://github.com/selssabilchikh-oss/Jurideazor.git
cd Jurideazor
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Environment configuration

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the example value with your own Groq API key.

**Security:** Never commit or share your `.env` file or API key. The `.env` file is excluded through `.gitignore`.

## 4. Data collection

Download the latest two French editions of the Journal officiel:

```powershell
python src/collect/download_jo.py
```

Download the latest three editions:

```powershell
python src/collect/download_jo.py --nombre 3
```

Download specific issues:

```powershell
python src/collect/download_jo.py --annee 2026 --numeros 82 83 --langue fr
```

Available languages: `fr` and `ar`.

Downloaded PDFs are stored in `data/raw/pdf/`. Collection metadata is stored in `data/processed/jo_metadata.json`.

Already downloaded PDFs are skipped on subsequent runs.

## 5. PDF extraction and OCR

Extract text from collected PDFs:

```powershell
python src/collect/extract_text.py
```

The extracted text files are stored in `data/raw/txt/`, with extraction metadata in `data/processed/jo_extraction.json`.

For scanned PDF pages, use the OCR script:

```powershell
python src/collect/ocr.py <pdf> <first_page> <last_page> --lang fra --out <output_file>
```

Example:

```powershell
python src/collect/ocr.py data/raw/pdf/F1996043.pdf 1 5 --lang fra --out data/raw/txt/ocr_output.txt
```

Tesseract OCR must be installed and configured for OCR processing.

## 6. Legal text preparation

The legal text preparation scripts are located in `src/parse/`.

Clean the original Loi 90-11 text:

```powershell
python src/parse/clean_loi.py
```

Split the prepared legal texts into articles:

```powershell
python src/parse/split_articles.py
```

These scripts generate or update files in `data/processed/`, including `articles.json`.

Run these preparation scripts only when their input files are available and when you intend to rebuild the corresponding processed data.

## 7. Knowledge graph

Build the legal knowledge graph:

```powershell
python src/graph/build_graph.py
```

Generated files:

- `data/graph/graphe.json`
- `data/graph/graphe.graphml`

Run all three graph queries:

```powershell
python src/graph/requetes.py
```

Run one query:

```powershell
python src/graph/requetes.py --question q1
python src/graph/requetes.py --question q2
python src/graph/requetes.py --question q3
```

The graph queries require `data/graph/graphe.json` to exist.

## 8. Search evaluation

Run BM25 and semantic search evaluation:

```powershell
python eval/run_eval.py
```

Run only BM25:

```powershell
python eval/run_eval.py bm25
```

Run only semantic search:

```powershell
python eval/run_eval.py semantic
```

The evaluation uses `eval/questions.json`.

Results are written to:

- `docs/recherche_resultats.md`
- `eval/resultats/bm25.json`
- `eval/resultats/semantic.json`

## 9. RAG assistant

Run the default Karim question:

```powershell
python -m src.rag.repondre
```

Run a specific evaluation question:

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

Available identifiers:

`KARIM`, `CQ4`, `CQ5`, `CQ6`, `CQ7`, `CQ8`, `CQ9`, `Q21`, `Q25`, `Q28`.

Force a new generation instead of using the cache:

```powershell
python -m src.rag.repondre KARIM --force
```

A cache hit does not call the LLM. A cache miss or forced generation makes one Groq API call.

## 10. LLM-only comparison

Run the LLM without the RAG pipeline:

```powershell
python -m src.rag.llm_seul
```

Optional arguments:

```powershell
python -m src.rag.llm_seul --model MODEL --question-file FILE --out FILE
```

This script makes one direct Groq API call per execution.

## 11. Reasoning trace

Generate the Karim reasoning trace:

```powershell
python -m src.rag.trace
```

The trace is written to `docs/trace_karim.md`. This script reads existing reasoning and cache data; it does not call the LLM.

## 12. Tests

Run the complete test suite:

```powershell
python -m unittest discover -s tests -v
```

Run only the RAG tests:

```powershell
python -m unittest tests.test_repondre -v
```

## 13. Interface

Start the web interface (FastAPI + HTML/JS, no build step):

```powershell
uvicorn app.api:app --reload
```

Then open http://127.0.0.1:8000. Six pages:

- **Assistant juridique**: evaluation questions (Karim, CQ4–CQ9, Q21, Q25, Q28) with the reasoning trace and the cited articles in their dated version.
- **Versions historiques**: timeline of the dated versions and the version in force at a given date.
- **Code du travail**: browse the law by title and chapter, French and Arabic side by side, with the graph relations of each article.
- **Comparaison AR / FR**: the 5 documented discrepancies, read from `docs/ecarts_ar_fr.md`.
- **Graphe juridique**: interactive neighbourhood of any node of `data/graph/graphe.json`.
- **Qualité du système**: search results (`eval/resultats/`) and the reasoning evaluation (`eval/resultats/correction_raisonnement.json`, filled after grading).

The interface only reads project files and cached answers. A free question is not supported yet: only the evaluation questions can be asked.

## 14. Project structure

```text
Jurideazor/
├── app/              # Web interface (api.py + static/)
├── data/
│   ├── raw/          # Downloaded PDFs and extracted text
│   ├── processed/    # Legal articles, versions and metadata
│   └── graph/        # Knowledge graph exports
├── docs/             # Project documentation and reports
├── eval/             # Evaluation questions and scripts
├── src/
│   ├── collect/      # Journal officiel collection and extraction
│   ├── filter/       # Document filtering
│   ├── graph/        # Knowledge graph construction and queries
│   ├── parse/        # Legal text preparation
│   ├── rag/          # RAG and LLM-only pipelines
│   ├── reasoning/    # Legal reasoning rules and chains
│   └── search/       # BM25 and semantic search
├── tests/            # Automated tests
├── requirements.txt
└── README.md
```

## 15. LLM API calls

The scripts that directly call Groq are:

- `src/rag/repondre.py`: one call per new answer generation; zero calls on cache hits.
- `src/rag/llm_seul.py`: one call per execution.

See `docs/appels_llm.md` for details.

### Collection verification

The collection process was tested with recent 2026 French Journal officiel issues.

- Downloaded `F2026082.pdf` and `F2026083.pdf`.
- Re-ran the collection script with the same parameters.
- Both existing files were skipped, confirming that repeated runs do not download duplicate PDFs.
- The metadata file `data/processed/jo_metadata.json` contains 20 issue entries at the time of the test.

## 16. Limites

- Jurideazor est un outil d'information juridique et ne remplace pas les conseils d'un avocat ou d'un professionnel du droit.
- Le corpus est limité à la loi 90-11 et à ses textes modificatifs, ainsi qu'à la Constitution de 2020.
- Certaines versions arabes des textes n'ont pas encore été relues manuellement. Elles sont signalées dans les données du projet.

## 17. Usage de l'IA

L'intelligence artificielle a été utilisée pour assister le développement du projet, notamment pour la génération de réponses, l'aide à la programmation et certaines tâches de rédaction et de documentation.

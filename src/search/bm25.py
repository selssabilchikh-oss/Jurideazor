
import json
import re
import unicodedata
from pathlib import Path

from rank_bm25 import BM25Okapi




ROOT = Path(__file__).resolve().parents[2]

ARTICLES_PATH = ROOT / "data" / "processed" / "articles.json"
QUESTIONS_PATH = ROOT / "eval" / "questions.json"
OUTPUT_PATH = ROOT / "eval" / "bm25_results.json"

TOP_K = 5



def normalize_text(text):

    if not text:
        return ""

    text = str(text).lower()

    text = unicodedata.normalize("NFD", text)
    text = "".join(
        char for char in text
        if unicodedata.category(char) != "Mn"
    )

  
    text = re.sub(r"[ًٌٍَُِّْـ]", "", text)
    text = re.sub(r"[أإآٱ]", "ا", text)
    text = re.sub(r"ى", "ي", text)
    text = re.sub(r"ة", "ه", text)

  
    text = re.sub(r"[^\w\s]", " ", text)

 
    text = re.sub(r"\s+", " ", text).strip()

    return text


def tokenize(text):

    normalized = normalize_text(text)

    return normalized.split()




def load_articles():

    if not ARTICLES_PATH.exists():
        raise FileNotFoundError(
            f"Articles file not found: {ARTICLES_PATH}"
        )

    with open(ARTICLES_PATH, "r", encoding="utf-8") as f:
        articles = json.load(f)

    if not isinstance(articles, list):
        raise ValueError(
            "articles.json must contain a JSON list"
        )

  
    articles = [
        article for article in articles
        if article.get("contenu")
    ]

    print(f"Total articles loaded: {len(articles)}")

    return articles




def load_questions():

    if not QUESTIONS_PATH.exists():
        raise FileNotFoundError(
            f"Questions file not found: {QUESTIONS_PATH}"
        )

    with open(QUESTIONS_PATH, "r", encoding="utf-8") as f:
        questions = json.load(f)

    if not isinstance(questions, list):
        raise ValueError(
            "questions.json must contain a JSON list"
        )

    questions_dict = {}

    for q in questions:

        question_id = q["id"]

        questions_dict[question_id] = {
            "langue": q["langue"],
            "question": q["question"],
            "query": q.get("query") or q["question"],
            "hors_perimetre": q.get("niveau") == "hors"
        }

    print(f"Total questions loaded: {len(questions_dict)}")

    return questions_dict




def build_bm25(articles):

    tokenized_corpus = []

    for article in articles:

     
        text = " ".join([
            str(article.get("texte", "")),
            str(article.get("numero", "")),
            str(article.get("titre", "")),
            str(article.get("chapitre", "")),
            str(article.get("contenu", ""))
        ])

        tokens = tokenize(text)

        tokenized_corpus.append(tokens)

    bm25 = BM25Okapi(tokenized_corpus)

    return bm25




def search_articles(question_data, articles):

    langue = question_data["langue"]
    query = question_data["query"]

 
    language_articles = [
        article for article in articles
        if article.get("langue") == langue
    ]

   
    if not language_articles:

        print(f"No articles found for language: {langue}")

        return []

    
    bm25 = build_bm25(language_articles)

  
    query_tokens = tokenize(query)

 
    scores = bm25.get_scores(query_tokens)

   
    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:TOP_K]

    results = []

    for rank, index in enumerate(ranked_indices, start=1):

        article = language_articles[index]

        result = {
            "rank": rank,
            "texte": article.get("texte"),
            "numero": article.get("numero"),
            "titre": article.get("titre"),
            "chapitre": article.get("chapitre"),
            "contenu": article.get("contenu"),
            "version": article.get("version"),
            "langue": article.get("langue"),
            "statut": article.get("statut"),
            "abroge_par": article.get("abroge_par"),
            "bm25_score": round(float(scores[index]), 4)
        }

        results.append(result)

    return results




def main():

    print("\n========== JURIDEAZOR - BM25 SEARCH ==========\n")

  
    articles = load_articles()
    questions = load_questions()

    all_results = {}

   
    for question_id, question_data in questions.items():

        print("\n--------------------------------------------")
        print(f"Question: {question_id}")
        print(f"Language: {question_data['langue']}")
        print(f"Question: {question_data['question']}")

       
        results = search_articles(
            question_data,
            articles
        )

        all_results[question_id] = {
            "question": question_data["question"],
            "langue": question_data["langue"],
            "hors_perimetre": question_data["hors_perimetre"],
            "results": results
        }

      
        if question_data["hors_perimetre"]:
            print("Status: OUT OF SCOPE")

        elif results:
            print(f"Top-{TOP_K} articles:")

            for result in results:
                print(
                    f"Rank {result['rank']} | "
                    f"{result['texte']} - "
                    f"Article {result['numero']} | "
                    f"Score: {result['bm25_score']}"
                )

        else:
            print("No results found.")


    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:

        json.dump(
            all_results,
            f,
            ensure_ascii=False,
            indent=4
        )

    print("\n============================================")
    print("BM25 SEARCH COMPLETED SUCCESSFULLY")
    print(f"Total questions processed: {len(all_results)}")
    print(f"Results saved to: {OUTPUT_PATH}")
    print("============================================\n")



SEUIL = {"fr": 20.09, "ar": 10.0}
SEUIL_COMBINE = {"fr": 13.0, "ar": 10.0}

_INDEX = {}


def _langue(question):
    return "ar" if re.search(r"[؀-ۿ]", question) else "fr"


def _index(langue):
    """Construit l'index BM25 d'une langue une seule fois."""
    if langue not in _INDEX:
        arts = [
            a for a in json.loads(
                ARTICLES_PATH.read_text(encoding="utf-8")
            )
            if a.get("contenu") and a.get("langue") == langue
        ]
        _INDEX[langue] = (arts, build_bm25(arts))
    return _INDEX[langue]


def search(question, k=5, seuil=True):
    """Retourne [(texte, numero, score), ...] du meilleur au moins bon.
    seuil=True : liste vide si la question est jugée hors corpus."""
    langue = _langue(question)
    arts, bm25 = _index(langue)
    scores = bm25.get_scores(tokenize(question))
    ordre = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:k]

    if seuil and (not ordre or scores[ordre[0]] < SEUIL[langue]):
        return []

    return [
        (arts[i]["texte"], arts[i]["numero"], float(scores[i]))
        for i in ordre
    ]


if __name__ == "__main__":
    main()

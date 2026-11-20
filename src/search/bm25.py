
import json
import re
import unicodedata
from pathlib import Path

from rank_bm25 import BM25Okapi




ROOT = Path(__file__).resolve().parents[2]

ARTICLES_PATH = ROOT / "data" / "processed" / "articles.json"
OUTPUT_PATH = ROOT / "eval" / "bm25_results.json"

TOP_K = 5




QUESTIONS = {
    "Q01": {
        "langue": "fr",
        "question": "Que prévoit le droit algérien du travail concernant le repos hebdomadaire ?",
        "query": "repos hebdomadaire travailleur durée conditions repos légal"
    },
    "Q02": {
        "langue": "fr",
        "question": "Quelles règles relatives au repos hebdomadaire étaient applicables en 2005 ?",
        "query": "repos hebdomadaire version historique année 2005 modification"
    },
    "Q03": {
        "langue": "fr",
        "question": "Un contrat de travail peut-il être conclu verbalement ?",
        "query": "contrat travail écrit non écrit relation preuve contrat"
    },
    "Q04": {
        "langue": "fr",
        "question": "Quelles sont les obligations de l'employeur concernant l'hygiène et la sécurité ?",
        "query": "employeur obligations hygiène sécurité médecine prévention travail"
    },
    "Q05": {
        "langue": "fr",
        "question": "Dans quelles situations un employeur peut-il recourir à un CDD ?",
        "query": "contrat durée déterminée CDD remplacement travail saisonnier conditions"
    },
    "Q06": {
        "langue": "fr",
        "question": "Quelles sont les principales obligations de l'employeur et du travailleur ?",
        "query": "obligations employeur travailleur responsabilités relation travail"
    },
    "Q07": {
        "langue": "fr",
        "question": "Comment retrouver la version actuellement applicable d'un article modifié ?",
        "query": "modification loi textes modificatifs version article applicable"
    },
    "Q08": {
        "langue": "fr",
        "question": "Quelle version d'un article faut-il appliquer à la date des faits ?",
        "query": "ancienne version article modification législative date application"
    },
    "Q09": {
        "langue": "fr",
        "question": "Quels sont les droits d'un travailleur licencié sans motif valable ?",
        "query": "licenciement abusif motif valable droits travailleur réintégration indemnisation"
    },
    "Q10": {
        "langue": "fr",
        "question": "Quelle est la durée légale du préavis de démission en France ?",
        "query": "droit français durée préavis démission salarié entreprise privée",
        "hors_perimetre": True
    },
    "Q11": {
        "langue": "fr",
        "question": "Comment le congé annuel payé est-il réglementé ?",
        "query": "congé annuel payé durée conditions droit travailleur"
    },
    "Q12": {
        "langue": "fr",
        "question": "Quelles règles s'appliquent au préavis après trois ans et quatre mois de travail ?",
        "query": "démission durée préavis ancienneté conventions accords collectifs"
    },
    "Q13": {
        "langue": "ar",
        "question": "ماذا كانت تنص عليه المادة 22 بخصوص مدة العمل الأسبوعية؟",
        "query": "المادة 22 المدة القانونية للعمل أربع وأربعون 44 ساعة أسبوعيا إلغاء الأمر 97-03"
    },
    "Q14": {
        "langue": "ar",
        "question": "في أي حالات يمكن اللجوء إلى الساعات الإضافية؟",
        "query": "الساعات الإضافية الضرورة الملحة الخدمة بصفة استثنائية الحوادث الأعمال المستعجلة"
    },
    "Q15": {
        "langue": "ar",
        "question": "ما هي الزيادة الدنيا مقابل أداء ساعات إضافية؟",
        "query": "الزيادة الساعات الإضافية خمسون بالمائة 50 بالمائة الأجر العادي"
    },
    "Q16": {
        "langue": "ar",
        "question": "هل يمكن للعامل التنازل عن عطلته السنوية المدفوعة الأجر؟",
        "query": "العطلة السنوية المدفوعة الأجر التنازل كليا جزئيا باطل"
    },
    "Q17": {
        "langue": "ar",
        "question": "ما هو الالتزام المتعلق بالمساواة في الأجور عن العمل المتساوي القيمة؟",
        "query": "المساواة في الأجور العمال عمل متساوي القيمة دون تمييز"
    }
}




def normalize_text(text):

    text = str(text).lower()

  
    text = unicodedata.normalize("NFKC", text)

   
    text = re.sub(r"[\u064B-\u065F\u0670ـ]", "", text)

   
    text = text.translate(str.maketrans({
        "أ": "ا",
        "إ": "ا",
        "آ": "ا",
        "ى": "ي",
        "ة": "ه",
        "ؤ": "و",
        "ئ": "ي"
    }))

  
    text = unicodedata.normalize("NFKD", text)
    text = "".join(
        c for c in text
        if not unicodedata.combining(c)
    )

 
    tokens = re.findall(r"\w+", text, flags=re.UNICODE)

    return tokens




def load_articles():

    if not ARTICLES_PATH.exists():
        raise FileNotFoundError(
            f"File not found: {ARTICLES_PATH}"
        )

    with open(ARTICLES_PATH, "r", encoding="utf-8") as f:
        articles = json.load(f)

    if not isinstance(articles, list):
        raise ValueError("articles.json must contain a JSON list")

    articles = [
        article for article in articles
        if article.get("contenu")
    ]

    print(f"Total articles loaded: {len(articles)}")

    return articles




def build_bm25(articles):

    documents = []

    for article in articles:

        text = " ".join([
            str(article.get("texte") or ""),
            str(article.get("numero") or ""),
            str(article.get("titre") or ""),
            str(article.get("chapitre") or ""),
            str(article.get("contenu") or "")
        ])

        documents.append(normalize_text(text))

    return BM25Okapi(documents)




def search_articles(question_data, articles):

 
    language_articles = [
        article for article in articles
        if article.get("langue") == question_data["langue"]
        and article.get("contenu")
    ]

    if not language_articles:
        return []

    bm25 = build_bm25(language_articles)

    query_tokens = normalize_text(question_data["query"])

    scores = bm25.get_scores(query_tokens)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    results = []

    for index in ranked_indices[:TOP_K]:

        article = language_articles[index]

        results.append({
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
        })

    return results




def main():

    articles = load_articles()

    all_results = {}

    print("\n===================================")
    print("JURIDEAZOR - BM25 SEARCH")
    print("===================================")

    for question_id, question_data in QUESTIONS.items():

        results = search_articles(question_data, articles)

        all_results[question_id] = {
            "question": question_data["question"],
            "query": question_data["query"],
            "langue": question_data["langue"],
            "hors_perimetre": question_data.get(
                "hors_perimetre", False
            ),
            "top_5": results
        }

        print(f"\n{question_id}: {question_data['question']}")

        for rank, result in enumerate(results, start=1):

            print(
                f"Rank {rank} | "
                f"{result['texte']} | "
                f"Article {result['numero']} | "
                f"Score: {result['bm25_score']} | "
                f"Status: {result['statut']}"
            )

    
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(
            all_results,
            f,
            ensure_ascii=False,
            indent=4
        )

    print("\n===================================")
    print("BM25 SEARCH COMPLETED")
    print(f"Results saved: {OUTPUT_PATH}")
    print("===================================")


if __name__ == "__main__":
    main()

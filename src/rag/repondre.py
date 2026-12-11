
"""Generate grounded answers for the 10 Jurideazor evaluation questions."""

import argparse
import hashlib
import json
import os
import re
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from src.reasoning.chaines import chaine_karim, question_competence
from src.reasoning.regles import anciennete, est_abroge, texte_prevaut, version_en_vigueur
from src.rag.verifier import verifier_citations

ROOT = Path(__file__).resolve().parents[2]
CACHE_DIR = ROOT / "data" / "cache"
ECARTS_FILE = ROOT / "docs" / "ecarts_ar_fr.md"
QUESTIONS_FILE = ROOT / "eval" / "questions.json"
MISSION_FILE = ROOT / "docs" / "mission.md"
DEFAULT_OUTPUT = ROOT / "docs" / "reponse_karim.md"

PROMPT_VERSION = "jurideazor-evaluation-v4"
DEFAULT_MODEL = "openai/gpt-oss-120b"

QUESTION_IDS = (
    "KARIM",
    "CQ4", "CQ5", "CQ6", "CQ7", "CQ8", "CQ9",
    "Q21", "Q25", "Q28",
)

COMPETENCE_QUESTIONS = {
    "CQ4": "Quels décrets d'application appliquent un article de la loi 90-11 ?",
    "CQ5": "Quels articles de la loi 90-11 traitent du préavis (délai-congé) ?",
    "CQ6": "Quels articles de la loi 90-11 renvoient à l'article 73 ?",
    "CQ7": "L'article 87 bis de la loi 90-11 est-il en vigueur ? Sinon, quel texte l'a abrogé ?",
    "CQ8": "Existe-t-il une version arabe relue de l'article 22 de la loi 90-11 ?",
    "CQ9": "Quels articles de la Constitution algérienne de 2020 parlent du droit de grève ?",
}
def load_karim_question():
    """Load the complete Karim case from docs/mission.md."""
    if not MISSION_FILE.exists():
        raise FileNotFoundError(
            f"Fichier introuvable : {MISSION_FILE}"
        )

    content = MISSION_FILE.read_text(encoding="utf-8")

    match = re.search(
        r"(?ms)^###\s+Énoncé\s*\n(.*?)(?=^#{1,6}\s|\Z)",
        content,
    )

    if not match:
        raise ValueError(
            "Section 'Énoncé' introuvable dans docs/mission.md."
        )

    question = match.group(1).strip()

    if not question:
        raise ValueError("La section 'Énoncé' de Karim est vide.")

    return question

def load_evaluation_questions():
    """Load the evaluation questions from eval/questions.json."""
    with QUESTIONS_FILE.open(encoding="utf-8") as file:
        questions = json.load(file)

    if not isinstance(questions, list):
        raise ValueError("eval/questions.json doit contenir une liste.")

    return {
        item["id"]: item
        for item in questions
        if isinstance(item, dict) and item.get("id")
    }


def collect_article_numbers(data):
    """
    Collect only article identifiers belonging to law 90-11.

    Examples:
      loi:90-11/art:12       -> 12
      loi:90-11/art:87 bis   -> 87 bis
      loi:90-11/art:73-5     -> 73-5

    References such as ord:96-21/art:2 are ignored.
    """
    numbers = set()

    pattern = re.compile(
        r"\bloi:90-11/art:(\d+(?:-\d+)?(?:\s+bis)?)\b",
        flags=re.IGNORECASE,
    )

    def walk(value):
        if isinstance(value, dict):
            for item in value.values():
                walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                walk(item)
        elif isinstance(value, str):
            for match in pattern.findall(value):
                numbers.add(match.strip().lower())

    walk(data)
    return numbers


def find_relevant_discrepancies(article_numbers):
    """Read only table rows under '## Écarts constatés'."""
    if not ECARTS_FILE.exists():
        return "Fichier docs/ecarts_ar_fr.md absent."

    lines = ECARTS_FILE.read_text(encoding="utf-8").splitlines()

    normalized_numbers = {
        str(number).strip().lower()
        for number in article_numbers
    }

    in_section = False
    in_table = False
    relevant_lines = []

    for line in lines:
        heading = re.match(r"^\s*(#{1,6})\s+(.+?)\s*$", line)

        if heading:
            if in_section:
                break

            in_section = (
                len(heading.group(1)) == 2
                and heading.group(2).strip().casefold()
                == "écarts constatés"
            )
            continue

        if not in_section:
            continue

        if not line.strip().startswith("|"):
            if in_table:
                break
            continue

        in_table = True

        cells = [
            cell.strip()
            for cell in line.strip().strip("|").split("|")
        ]

        if not cells:
            continue

        # Ignore Markdown separator rows.
        if all(
            re.fullmatch(r":?-{2,}:?", cell.replace(" ", ""))
            for cell in cells
        ):
            continue

        article_match = re.fullmatch(
            r"(?:art\.?\s*)?(\d+(?:-\d+)?(?:\s+bis)?)",
            cells[0],
            flags=re.IGNORECASE,
        )

        if not article_match:
            continue

        article_number = article_match.group(1).strip().lower()

        if article_number in normalized_numbers:
            relevant_lines.append(line)

    if not relevant_lines:
        return (
            "Aucun écart AR/FR documenté dans le tableau "
            "« Écarts constatés » ne concerne les articles cités."
        )

    return "\n".join(relevant_lines)


def build_chain(question_id):
    """Build the reasoning chain for one supported evaluation question."""
    if question_id not in QUESTION_IDS:
        raise ValueError(
            f"Question inconnue : {question_id}. "
            f"Identifiants acceptés : {', '.join(QUESTION_IDS)}"
        )

    if question_id == "KARIM":
        return chaine_karim()

    if question_id.startswith("CQ"):
        # CQ4 -> Q4, CQ5 -> Q5, etc.
        return question_competence(question_id[1:])

    evaluation_questions = load_evaluation_questions()

    if question_id not in evaluation_questions:
        raise ValueError(
            f"La question {question_id} est absente de questions.json."
        )

    config = evaluation_questions[question_id]

    references = config.get("articles_reference") or []

    article_reference = next(
        (
            reference
            for reference in references
            if len(reference) >= 2
            and reference[0].strip().casefold() == "loi 90-11"
        ),
        None,
    )

    if article_reference is None:
        raise ValueError(
            f"Aucune référence à la loi 90-11 pour {question_id}."
        )

    article_number = str(article_reference[1]).strip()
    article_id = f"loi:90-11/art:{article_number}"
    date_reference = config.get("date_faits")

    if not date_reference:
        raise ValueError(
            f"Date des faits absente pour la question {question_id}."
        )

    # Retrieve both language editions when available.
    versions = {
        "fr": version_en_vigueur(
            article_id,
            date_reference,
            langue="fr",
        ),
        "ar": version_en_vigueur(
            article_id,
            date_reference,
            langue="ar",
        ),
    }

    # Check the abrogation status at the same reference date.
    abrogation = est_abroge(article_id, date_reference)

    return {
        "question_id": question_id,
        "date_faits": date_reference,
        "article": article_id,
        "versions": versions,
        "abrogation": abrogation,
        "autres_textes": config.get("autres_textes"),
    }


def build_prompt(
    chain,
    discrepancy_context,
    question_id,
    question,
    language="fr",
):
    """Build one common prompt for all evaluation questions."""
    # JSON compact : conserve toutes les preuves sans gaspiller des tokens
    # avec l'indentation, notamment pour le cas KARIM.
    evidence = json.dumps(
        chain,
        ensure_ascii=False,
        separators=(",", ":"),
    )

    if language == "ar":
        language_instruction = """
يجب أن تكون الإجابة كاملة باللغة العربية فقط.
استعمل المصطلحات القانونية العربية، ولا تستعمل الفرنسية
أو الإنجليزية في العناوين أو الشرح.

التنسيق الإجباري:

أ) الإجابة المختصرة
أجب مباشرة عن السؤال، مع التمييز بين العناصر المؤكدة
والعناصر غير المؤكدة، واحترام تاريخ الوقائع.

ب) الشرح والتعليل
اشرح الأدلة القانونية المتوفرة وكيفية تطبيقها على السؤال.
احترم النسخة القانونية السارية في تاريخ الوقائع.
لا تخلط بين القانون المطبق وقت الوقائع والتعديلات اللاحقة.

ج) المواد القانونية والنسخ
اعرض كل مادة قانونية في قائمة نقطية مستقلة، واذكر عند توفر المعلومات:
- رقم المادة ومصدر النص القانوني.
- تاريخ توقيع النص، وتاريخ نشره في الجريدة الرسمية.
- اللغة والنسخة والصفحة.
- تاريخ بداية الصلاحية وتاريخ نهايتها.
- المحتوى القانوني المفيد للسؤال.
- حالة المراجعة وحدود التحقق.

ممنوع استعمال جداول Markdown في هذا القسم.
لا تدمج معلومات النسخة العربية والفرنسية إذا كانت بياناتهما مختلفة.
ميّز صراحة بين تاريخ توقيع النص، وتاريخ نشره في الجريدة الرسمية، وتاريخ دخوله حيز التطبيق؛ ولا تخلط بينها.
إذا انتهت صلاحية مادة قانونية، اذكر تاريخ النهاية كما ورد في البيانات.
لا تصف الإلغاء أو التعديل بأنه محتمل إذا كانت البيانات تثبت طبيعته.
ولا تستنتج إجراءً تشريعياً غير مثبت في الأدلة.

د) مستوى الثقة والحدود
اشرح ما تسمح البيانات بإثباته وما لا تسمح بحسمه.
لا تخترع معلومات غير موجودة في البيانات.
"""
        review_instruction = """
إذا لم تتضمن البيانات حالة مراجعة صريحة للنسخة القانونية،
اكتب: «غير محدد».
ممنوع استنتاج أن النسخة تمت مراجعتها أو تأكيد مراجعتها
دون وجود دليل صريح في البيانات.
"""
    else:
        language_instruction = """
Réponds entièrement en français clair et accessible.

FORMAT OBLIGATOIRE :

a) Réponse courte
Réponds directement à la question en distinguant les éléments
établis de ceux qui restent incertains.

b) Explication et raisonnement
Explique les preuves disponibles et leur application à la question.
Respecte la version juridique applicable à la date des faits.
Ne confonds pas le droit applicable au moment des faits
avec les modifications législatives ultérieures.

c) Articles cités et versions
Présente chaque article dans une liste à puces distincte.
Indique lorsque disponible :
- numéro de l'article et texte source ;
- date de signature du texte et date de publication au Journal officiel (JO) ;
- langue, édition et page ;
- dates de début et de fin de validité ;
- contenu juridique utile ;
- statut de relecture et limites de vérification.

N'utilise pas de tableaux Markdown dans cette section.
Ne fusionne pas les informations des éditions arabe et française
si leurs données sont différentes.
Distingue explicitement la date de signature du texte, la date de publication au Journal officiel (JO) et la date d'entrée en vigueur ; ne les confonds jamais.
Si la validité d'un article est terminée, indique la date
de fin telle qu'elle figure dans les données.
Ne qualifie pas une abrogation ou une modification de probable
si les données en établissent la nature.
N'invente aucune procédure législative non prouvée.

d) Niveau de confiance et limites
Explique ce que les données permettent d'établir
et ce qu'elles ne permettent pas de trancher.
N'invente aucune information absente des données.
"""
        review_instruction = """
Si le statut de relecture n'est pas explicitement présent
dans les données, écris exactement « non indiqué ».
N'affirme jamais qu'une relecture est confirmée ou effectuée
sans preuve explicite dans les données.
"""

    return f"""
Tu es un assistant juridique spécialisé en droit algérien.

QUESTION ({question_id}) :
{question}

PREUVES DU CORPUS (JSON) :
{evidence}

ÉCARTS AR/FR :
{discrepancy_context}

RÈGLES :
- Fonde chaque conclusion uniquement sur les données fournies.
- N'invente ni texte, ni article, ni date, ni durée, ni conséquence.
- Distingue faits établis, faits déclarés et hypothèses.
- Respecte la version applicable à la date des faits.
- Cite les références, JO, dates et statuts disponibles.
- Ne présente jamais une version indisponible comme disponible.
- Ne présente pas une version absente ou non relue comme vérifiée.
- {review_instruction}
- Signale les preuves manquantes ; l'absence d'un lien du graphe
  ne prouve pas l'inexistence d'un droit.
- Distingue publication et entrée en vigueur si les données le permettent.
- Signale les écarts AR/FR pertinents sans choisir arbitrairement.
- N'extrapole pas, ne transforme pas une hypothèse en certitude,
  ne calcule pas d'indemnité et ne promets aucun résultat judiciaire.

{language_instruction}
""".strip()

def generate_answer(
    model,
    prompt,
    force=False,
    question_id="KARIM",
):
    """Use the question-specific cache or make one LLM call."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    cache_key = hashlib.sha256(
        (
            f"{PROMPT_VERSION}\n"
            f"{question_id}\n"
            f"{model}\n"
            f"{prompt}"
        ).encode("utf-8")
    ).hexdigest()

    safe_question_id = re.sub(
        r"[^a-zA-Z0-9_-]",
        "_",
        question_id.lower(),
    )

    cache_file = (
        CACHE_DIR
        / f"reponse_{safe_question_id}_{cache_key}.json"
    )

    if cache_file.exists() and not force:
        try:
            cached = json.loads(
                cache_file.read_text(encoding="utf-8")
            )
            if cached.get("answer"):
                return cached["answer"], 0, True, cache_file
        except (json.JSONDecodeError, OSError):
            # Invalid cache: regenerate the answer.
            pass

    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY introuvable. Vérifie le fichier .env "
            "à la racine du projet."
        )

    from groq import Groq

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "Tu es un assistant juridique prudent. "
                    "Tu respectes strictement les preuves fournies "
                    "et tu n'inventes jamais de règle."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0,
    )

    answer = response.choices[0].message.content

    if not answer or not answer.strip():
        raise RuntimeError("Le modèle a retourné une réponse vide.")

    answer = answer.strip()

    cache_data = {
        "question_id": question_id,
        "model": model,
        "prompt_version": PROMPT_VERSION,
        "answer": answer,
        "created_at": datetime.now().astimezone().isoformat(),
        "llm_calls_to_generate": 1,
    }

    cache_file.write_text(
        json.dumps(cache_data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return answer, 1, False, cache_file


def repondre(
    question_id,
    model=DEFAULT_MODEL,
    force=False,
):
    """Generate an answer for one of the 10 evaluation questions."""
    question_id = question_id.strip().upper()

    if question_id not in QUESTION_IDS:
        raise ValueError(
            f"Question inconnue : {question_id}. "
            f"Identifiants acceptés : {', '.join(QUESTION_IDS)}"
        )
    if question_id == "KARIM":
        question = load_karim_question()
        language = "fr"
    elif question_id.startswith("CQ"):
        question = COMPETENCE_QUESTIONS[question_id]
        language = "fr"
    else:
        config = load_evaluation_questions()[question_id]
        question = config["question"]
        language = config["langue"]

    chain = build_chain(question_id)

    article_numbers = collect_article_numbers(chain)
    discrepancies = find_relevant_discrepancies(article_numbers)

    prompt = build_prompt(
        chain=chain,
        discrepancy_context=discrepancies,
        question_id=question_id,
        question=question,
        language=language,
    )

    answer, calls, cache_hit, cache_file = generate_answer(
        model=model,
        prompt=prompt,
        force=force,
        question_id=question_id,
    )

    return {
        "question_id": question_id,
        "question": question,
        "langue": language,
        "chain": chain,
        "answer": answer,
        "llm_calls": calls,
        "cache_hit": cache_hit,
        "cache_file": str(cache_file),
        "discrepancies": discrepancies,
    }


def write_report(output, result, model):
    """Write a report for any supported evaluation question."""
    output.parent.mkdir(parents=True, exist_ok=True)

    chain_json = json.dumps(
        result["chain"],
        ensure_ascii=False,
        indent=2,
    )

    is_arabic = result.get("langue") == "ar"
    question_id = result["question_id"]

    discrepancies_text = result["discrepancies"]

    if is_arabic and discrepancies_text.startswith(
        "Aucun écart AR/FR documenté"
    ):
        discrepancies_text = (
            "لا توجد اختلافات موثقة بين النسختين العربية والفرنسية "
            "تتعلق بالمواد القانونية المستشهد بها."
        )

    methodology_note = ""

    if question_id in {"Q21", "Q25", "Q28"}:
        if is_arabic:
            methodology_note = """
## ملاحظة منهجية

بالنسبة إلى هذا السؤال، فإن المادة القانونية المرجعية
وتاريخ الوقائع مأخوذان من بيانات `eval/questions.json`:
- `articles_reference` يحدد المادة القانونية المرجعية.
- `date_faits` يحدد تاريخ الوقائع.

هذه المعلومات مُدخلة مسبقاً إلى النظام،
وليست نتيجة بحث آلي مستقل.
يجب أخذ هذا القيد بعين الاعتبار عند تقييم قدرات
البحث والاستدلال لدى النظام.
"""
        else:
            methodology_note = """
## Limite méthodologique

Pour cette question, l'article de référence et la date des faits
proviennent des annotations de `eval/questions.json` :
- `articles_reference` fournit l'article de référence.
- `date_faits` fournit la date des faits.

Ces informations sont fournies au système comme données d'entrée.
Elles ne sont pas déterminées par une recherche automatique.

Cette limite doit être prise en compte lors de l'évaluation
des capacités de recherche et de raisonnement du système.
"""

    if is_arabic:
        report_title = f"إجابة المساعد القانوني – {question_id}"
        question_label = "السؤال"
        model_label = "النموذج"
        generation_label = "تاريخ الإنشاء"
        calls_label = "عدد استدعاءات النموذج"
        cache_label = "استُخدمت الذاكرة المؤقتة"
        reasoning_title = "بيانات الاستدلال"
        discrepancies_title = "الاختلافات ذات الصلة بين النسختين العربية والفرنسية"
        answer_title = "الإجابة"
        conclusion_title = "الاستنتاج المستخلص من سلسلة الاستدلال"
        cache_value = "نعم" if result["cache_hit"] else "لا"
    else:
        report_title = f"Réponse RAG – {question_id}"
        question_label = "Question"
        model_label = "Modèle"
        generation_label = "Date de génération"
        calls_label = "Appels LLM durant cette exécution"
        cache_label = "Cache utilisé"
        reasoning_title = "Données du raisonnement"
        discrepancies_title = "Écarts AR/FR pertinents"
        answer_title = "Réponse"
        conclusion_title = "Conclusion issue de la chaîne de raisonnement"
        cache_value = "Oui" if result["cache_hit"] else "Non"

    report = f"""# {report_title}

- **{question_label} :** {result["question"]}
- **{model_label} :** {model}
- **{generation_label} :** {datetime.now().astimezone():%Y-%m-%d %H:%M %Z}
- **{calls_label} :** {result["llm_calls"]}
- **{cache_label} :** {cache_value}

{methodology_note}

## {reasoning_title}

```json
{chain_json}
```

## {discrepancies_title}

{discrepancies_text}

## {answer_title}

{result["answer"]}
"""

    if "conclusion" in result["chain"]:
        report += (
            f"\n## {conclusion_title}\n\n"
            + str(result["chain"]["conclusion"])
            + "\n"
        )

    output.write_text(report, encoding="utf-8")

    print(f"Rapport enregistré : {output}")
    print(
        "Appels LLM durant cette exécution : "
        f"{result['llm_calls']}"
    )
    print(
        "Cache utilisé : "
        f"{'Oui' if result['cache_hit'] else 'Non'}"
    )

# ---------------------------------------------------------------------------
# Question libre : repondre_question(question, date=None, langue="fr")
# ---------------------------------------------------------------------------

# Nom du texte dans articles.json -> identifiant du texte dans le graphe
# (même correspondance que data/graph/ontologie.json, « textes_articles »).
TEXTES_IDS = {
    "Loi 90-11": "loi:90-11",
    "Loi 22-16": "loi:90-11",   # les art. 56 bis ajoutés en 2022 appartiennent à la loi 90-11
    "Ordonnance 96-21": "ord:96-21",
    "Constitution": "const:2020",
}

MESSAGE_REFUS = "Je ne trouve pas de règle dans le corpus pour répondre à cette question."
def question_hors_juridiction_algerienne(question):
    """Détecte une demande explicite d'application du droit français."""
    q = re.sub(r"\s+", " ", question.lower()).strip()

    marqueurs_francais = (
        r"\ben france\b",
        r"\ben droit français\b",
        r"\bdroit français\b",
        r"\blégislation française\b",
        r"\bloi française\b",
        r"\bselon le droit français\b",
        r"\bselon la loi française\b",
    )

    mention_algerie = re.search(
        r"\b(algérie|algérien|algérienne)\b", q
    )

    comparaison = re.search(
        r"\b(compare|comparaison|différence|différences|comparer)\b", q
    )

    demande_france = any(re.search(p, q) for p in marqueurs_francais)

    return demande_france and not (mention_algerie and comparaison)

def chercher_articles(question, k=5, seuil=True):
    """Recherche combinee BM25 + semantique, avec refus conjoint."""
    if seuil and question_hors_juridiction_algerienne(question):
        return []

    resultats_semantiques = []
    resultats_bm25 = []
    erreurs = []
    semantic_disponible = False
    bm25_disponible = False

    try:
        from src.search.semantic import search as search_semantique
        from src.search.semantic import THRESHOLD as SEUIL_SEMANTIQUE

        resultats_semantiques = search_semantique(
            question, k=k * 2, seuil=False
        )
        semantic_disponible = True
    except Exception as e:
        erreurs.append(e)
        print(f"Recherche semantique indisponible : {e}")

    try:
        from src.search.bm25 import search as search_bm25, _langue, SEUIL_COMBINE

        resultats_bm25 = search_bm25(
            question, k=k * 2, seuil=False
        )
        langue = _langue(question)
        bm25_disponible = True
    except Exception as e:
        erreurs.append(e)
        print(f"Recherche BM25 indisponible : {e}")

    if not semantic_disponible and not bm25_disponible:
        raise RuntimeError(
            "Impossible d'effectuer la recherche : aucun moteur disponible."
        ) from erreurs[0]

    if seuil:
        if semantic_disponible and resultats_semantiques:
            refus_semantique = (
                resultats_semantiques[0][2] < SEUIL_SEMANTIQUE
            )
        else:
            refus_semantique = semantic_disponible

        if bm25_disponible and resultats_bm25:
            seuil_bm25 = SEUIL_COMBINE[langue]
            refus_bm25 = resultats_bm25[0][2] < seuil_bm25
        else:
            refus_bm25 = bm25_disponible

        if semantic_disponible and bm25_disponible:
            score_semantique = (
                resultats_semantiques[0][2] if resultats_semantiques else 0.0
            )
            seuil_securite_semantique = 0.65

            if refus_semantique or (
                refus_bm25 and score_semantique < seuil_securite_semantique
            ):
                return []
        elif semantic_disponible and refus_semantique:
            return []
        elif bm25_disponible and refus_bm25:
            return []

    articles = []
    vus = set()

    for resultats in (resultats_semantiques, resultats_bm25):
        for texte, numero, score in resultats:
            texte_id = TEXTES_IDS.get(texte)
            if texte_id is None:
                continue

            article_id = f"{texte_id}/art:{numero}"
            if article_id in vus:
                continue

            vus.add(article_id)
            articles.append({
                "article": article_id,
                "score": round(float(score), 3)
            })

            if len(articles) >= k:
                return articles

    return articles

ARTICLES_FILE = ROOT / "data" / "processed" / "articles.json"


def texte_articles_json(article_id, langue="fr"):
    """Texte d'un article dans articles.json (sans dates de version)."""
    texte_id, numero = article_id.split("/art:")
    noms = [nom for nom, tid in TEXTES_IDS.items() if tid == texte_id]
    candidats = [
        a for a in json.loads(ARTICLES_FILE.read_text(encoding="utf-8"))
        if a.get("texte") in noms and str(a.get("numero")) == numero
    ]
    meme_langue = [a for a in candidats if a.get("langue") == langue]
    choix = (meme_langue or candidats or [None])[0]
    return choix.get("contenu") if choix else None


def preparer_articles(articles, date_reference, langue="fr"):
    """Étapes 2 et 3 : version en vigueur à la date, puis retrait des articles abrogés.

    Renvoie (gardes, ecartes) :
    - gardes  : articles envoyés au LLM, avec leur texte et la version utilisée ;
    - ecartes : articles abrogés à la date (non envoyés au LLM, mais signalés).
    """
    gardes, ecartes = [], []
    for item in articles:
        article_id = item["article"]

        abrogation = est_abroge(article_id, date_reference)
        if abrogation.get("abroge"):
            ecartes.append({
                "article": article_id,
                "raison": "abrogé",
                "date_abrogation": abrogation.get("date_abrogation"),
                "source_abrogation": abrogation.get("source_abrogation"),
            })
            continue

        version = version_en_vigueur(article_id, date_reference, langue=langue)
        if version.get("statut") == "version_disponible":
            contenu = version.get("contenu")
            datee = True
        else:
            contenu = texte_articles_json(article_id, langue)
            datee = False

        if not contenu:
            ecartes.append({"article": article_id, "raison": "texte introuvable"})
            continue

        gardes.append({
            "article": article_id,
            "score": item.get("score"),
            "contenu": contenu,
            "version_datee": datee,
            "date_debut": version.get("date_debut"),
            "date_fin": version.get("date_fin"),
            "texte_source": version.get("texte_source"),
            "jo": version.get("jo"),
            "page": version.get("page"),
        })
    return gardes, ecartes

MOIS_FR = {
    "janvier": 1, "février": 2, "fevrier": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6,
    "juillet": 7, "août": 8, "aout": 8, "septembre": 9, "octobre": 10,
    "novembre": 11, "décembre": 12, "decembre": 12,
}

# Une date juste après « loi … du », « ordonnance … du », « رقم … », « المؤرخ في » est la date
# d'un texte (sa signature), pas la date des faits : on l'ignore.
TEXTE_AVANT_DATE = re.compile(
    r"(?:\b(?:loi|ordonnance|décret|decret|arrêté|arrete)\b[^.;:?!]{0,40}\bdu\s*(?:\d{1,2}(?:er)?\s*)?$"
    r"|رقم[^.;:؟!]{0,40}$"
    r"|مؤرخ\s+في\s*(?:\d{1,2}\s*)?$)",
    flags=re.IGNORECASE,
)


def _date_de_texte(question, debut):
    """True si la date qui commence à la position `debut` est la date d'un texte juridique."""
    return bool(TEXTE_AVANT_DATE.search(question[max(0, debut - 60):debut]))

def extraire_dates(question):
    """Trouve les dates écrites dans la question, dans l'ordre (format AAAA-MM-JJ)."""
    trouvees = []
    motifs = [
        (r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", lambda m: (m[3], m[2], m[1])),   # 01/03/2018
        (r"\b(\d{4})-(\d{1,2})-(\d{1,2})\b", lambda m: (m[1], m[2], m[3])),   # 2018-03-01
        (r"\b(\d{1,2})(?:er)?\s+(" + "|".join(MOIS_FR) + r")\s+(\d{4})\b",     # 1er mars 2018
         lambda m: (m[3], MOIS_FR[m[2].lower()], m[1])),
    ]
    for motif, convertir in motifs:
        for m in re.finditer(motif, question, flags=re.IGNORECASE):
            if _date_de_texte(question, m.start()):
                continue  # date d'un texte (« loi 90-11 du 21 avril 1990 »)
            annee, mois, jour = convertir(m)
            try:
                d = datetime(int(annee), int(mois), int(jour)).date()
            except ValueError:
                continue  # date impossible (ex. 31/02)
            trouvees.append((m.start(), d.isoformat()))
    return [d for _, d in sorted(trouvees)]


def calcul_anciennete(question):
    """Étape 4 : si la question donne deux dates, calcule la durée en code."""
    dates = extraire_dates(question)
    if len(dates) < 2:
        return None
    debut, fin = dates[0], dates[1]
    try:
        duree = anciennete(debut, fin)
    except ValueError:
        return {"debut": debut, "fin": fin, "erreur": "la date de fin est avant la date de début"}
    return {"debut": debut, "fin": fin, **duree}

MOIS_AR = {
    "جانفي": 1, "يناير": 1, "فيفري": 2, "فبراير": 2, "مارس": 3, "أفريل": 4, "ابريل": 4, "أبريل": 4,
    "ماي": 5, "مايو": 5, "جوان": 6, "يونيو": 6, "جويلية": 7, "يوليو": 7, "أوت": 8, "غشت": 8,
    "أغسطس": 8, "سبتمبر": 9, "أكتوبر": 10, "نوفمبر": 11, "ديسمبر": 12,
}


def analyser_date_question(question):
    """Date des faits écrite dans la question, et sa forme.

    Renvoie {"date": "AAAA-MM-JJ" ou None, "forme": "complete" | "mois" | "annee" | None, "nb_dates": n}.
    Ordre : date complète (la dernière si plusieurs), puis mois + année (→ 1er du mois),
    puis année seule (→ 1er juin, convention du jeu de test). Les dates de textes sont ignorées.
    """
    completes = extraire_dates(question)
    if completes:
        return {"date": completes[-1], "forme": "complete", "nb_dates": len(completes)}

    mois = "|".join(list(MOIS_FR) + list(MOIS_AR))
    for m in re.finditer(r"(?<!\d)(" + mois + r")\s+(\d{4})(?!\d)", question, flags=re.IGNORECASE):
        if _date_de_texte(question, m.start()):
            continue
        numero_mois = MOIS_FR.get(m.group(1).lower()) or MOIS_AR.get(m.group(1))
        return {"date": f"{m.group(2)}-{numero_mois:02d}-01", "forme": "mois", "nb_dates": 1}

    for m in re.finditer(r"(?:\ben|\bannée|\bannee|سنة|عام)\s+((?:19|20)\d{2})(?!\d)", question, flags=re.IGNORECASE):
        if _date_de_texte(question, m.start()):
            continue
        return {"date": f"{m.group(1)}-06-01", "forme": "annee", "nb_dates": 1}

    return {"date": None, "forme": None, "nb_dates": 0}


def date_de_la_question(question):
    """Date des faits écrite dans la question (AAAA-MM-JJ) ou None."""
    return analyser_date_question(question)["date"]

PROMPT_LIBRE = "jurideazor-question-libre-v2"


def hierarchie_textes(gardes):
    """texte_prevaut : si les articles viennent de textes de rangs différents."""
    textes = sorted({a["article"].split("/art:")[0] for a in gardes})
    comparaisons = []
    for i, a in enumerate(textes):
        for b in textes[i + 1:]:
            r = texte_prevaut(a, b)
            if r.get("statut") in ("texte_a", "texte_b"):
                gagnant = a if r["statut"] == "texte_a" else b
                comparaisons.append(f"{gagnant} prévaut (rang {r['rang_a']} pour {a}, rang {r['rang_b']} pour {b})")
    return comparaisons


def construire_prompt_libre(question, date_reference, langue, gardes, ecartes, duree, hierarchie, ecarts_ar_fr=""):
    """Étape 5a : le prompt, avec uniquement les articles retenus."""
    preuves = [
        {
            "article": a["article"],
            "texte": a["contenu"],
            "version": (f"{a['date_debut']} → {a['date_fin'] or 'en vigueur'} ({a['texte_source']}, {a['jo']})"
                        if a["version_datee"] else "version non datée (texte de articles.json)"),
        }
        for a in gardes
    ]
    langue_reponse = "en arabe" if langue == "ar" else "en français"
    return f"""[{PROMPT_LIBRE}]
Tu es un assistant juridique sur le droit du travail algérien. Tu informes, tu ne remplaces pas un avocat.

QUESTION : {question}
DATE DE RÉFÉRENCE : {date_reference}

ARTICLES DU CORPUS (seuls articles autorisés) :
{json.dumps(preuves, ensure_ascii=False, indent=2)}

ARTICLES ÉCARTÉS (abrogés à la date, à ne pas présenter comme applicables) :
{json.dumps(ecartes, ensure_ascii=False)}

CALCUL FAIT PAR LE CODE (à reprendre tel quel, ne recalcule pas) :
{json.dumps(duree, ensure_ascii=False)}

HIÉRARCHIE DES TEXTES (en cas de contradiction, le texte de rang supérieur l'emporte) :
{json.dumps(hierarchie, ensure_ascii=False)}

ÉCARTS CONSTATÉS ENTRE L'ÉDITION ARABE (ORIGINALE) ET LA TRADUCTION FRANÇAISE :
{ecarts_ar_fr}

RÈGLES :
- Utilise uniquement les articles ci-dessus. N'invente aucun article, numéro, date, durée ni montant.
- Chaque affirmation doit pouvoir être rattachée à un article cité.
- Si les articles ne permettent pas de répondre, dis-le dans la réponse courte et mets "confiance" à "faible".
- Réponds {langue_reponse}.
- Si un écart AR/FR concerne un article cité, l'édition arabe fait foi : la réponse courte
  et l'explication donnent la valeur de l'édition arabe, puis signalent l'écart avec la
  traduction française. La réponse courte ne doit jamais contredire l'explication.

Réponds UNIQUEMENT avec un objet JSON valide, sans texte autour, de la forme :
{{"reponse_courte": "...", "explication": "...", "citations": ["loi:90-11/art:18"],
  "confiance": "élevée | moyenne | faible", "limites": ["..."]}}
"citations" ne contient que des identifiants pris dans la liste des articles ci-dessus.
"""


def lire_json_llm(texte):
    """Étape 5b : le LLM renvoie du texte ; on en extrait l'objet JSON."""
    debut, fin = texte.find("{"), texte.rfind("}")
    if debut == -1 or fin == -1:
        raise ValueError("Le LLM n'a pas renvoyé de JSON.")
    return json.loads(texte[debut:fin + 1])

def nettoyer_limites(limites):
    """Retire « Aucune limitation particulière » (et variantes) quand d'autres limites existent."""
    vides = re.compile(r"^\s*(aucune?|pas de|لا توجد)\b.*(limit|particuli|قيود|حدود)", re.IGNORECASE)
    limites = [l for l in limites if l and l.strip()]
    autres = [l for l in limites if not vides.search(l)]
    return autres if autres else limites

def appeler_llm_libre(prompt, gardes, force=False):
    """Étape 5c : appel au LLM (avec le cache de generate_answer) et lecture du JSON.

    Les citations sont renvoyées telles que le LLM les a écrites : c'est verifier.py
    qui rejette celles qui n'existent pas ou n'ont pas été envoyées au LLM (on peut
    ainsi compter les citations inventées).
    Si le LLM ne renvoie pas un JSON valide, on renvoie une réponse « confiance faible »
    au lieu de faire échouer toute la requête.
    """
    texte, appels, cache_hit, _ = generate_answer(
        model=DEFAULT_MODEL, prompt=prompt, force=force, question_id="LIBRE"
    )
    try:
        donnees = lire_json_llm(texte)
    except (ValueError, json.JSONDecodeError):
        donnees = {
            "reponse_courte": "La réponse du modèle n'a pas pu être lue ; elle n'est pas affichée.",
            "explication": "",
            "citations": [],
            "confiance": "faible",
            "limites": ["Réponse du LLM au format JSON invalide."],
        }
    if not isinstance(donnees.get("citations"), list):
        donnees["citations"] = []
    return donnees, appels, cache_hit

def repondre_question(question, date=None, langue="fr", force=False):
    """Question libre : recherche → version → abrogation → calcul → LLM → vérification → cache.

    Format de sortie attendu par l'interface (app/api.py), plus 3 champs pour l'évaluation
    (articles_trouves, versions, verification).
    """
        # Date de référence : paramètre date, sinon date écrite dans la question, sinon date du jour.
    analyse = {"date": None, "forme": None, "nb_dates": 0} if date else analyser_date_question(question)
    date_question = analyse["date"]
    date_reference = date or date_question or datetime.now().date().isoformat()
    origine_date = "paramètre" if date else ("question" if date_question else "date du jour")

    # Limites sur la date retenue (dites à l'utilisateur).
    limites_date = []
    if origine_date == "date du jour":
        limites_date.append(f"Aucune date dans la question : réponse donnée à la date du jour ({date_reference}).")
    elif analyse["forme"] == "annee":
        limites_date.append(f"Année seule dans la question : version retenue au 1er juin {date_reference[:4]}.")
    if analyse["nb_dates"] > 1:
        jour, mois, annee = date_reference.split("-")[::-1]
        limites_date.append(f"Plusieurs dates dans la question : date retenue {jour}/{mois}/{annee}.")
    trace = []
    trace.append({"texte": f"Date de référence : {date_reference}", "ok": origine_date != "date du jour",
                  "detail": f"source : {origine_date}"})

    # 1. Recherche sémantique + seuil de refus
    trouves = chercher_articles(question)
    trace.append({"texte": f"Recherche : {len(trouves)} article(s) au-dessus du seuil",
                  "ok": bool(trouves), "detail": ", ".join(a["article"] for a in trouves)})
    if not trouves:
        message = ("لا أجد قاعدة في المدونة للإجابة عن هذا السؤال." if langue == "ar" else MESSAGE_REFUS)
        return {
            "reponse_courte": message, "explication": "", "citations": [],
            "confiance": "", "limites": ["Aucun article du corpus ne dépasse le seuil de similarité."],
            "refus": True, "trace": trace, "appels_llm": 0, "cache": False,
            "articles_trouves": [], "versions": [], "verification": None,
        }

    # 2-3. Version en vigueur à la date et retrait des articles abrogés
    gardes, ecartes = preparer_articles(trouves, date_reference, langue)
    trace.append({"texte": f"Versions à la date du {date_reference}", "ok": bool(gardes),
                  "detail": f"{len(gardes)} retenu(s), {len(ecartes)} écarté(s)"})
    for e in ecartes:
        trace.append({"texte": f"{e['article']} écarté", "ok": False,
                      "detail": f"{e['raison']} {e.get('date_abrogation') or ''}".strip()})
    versions = [{k: a[k] for k in ("article", "date_debut", "date_fin", "texte_source", "jo", "page")}
                | {"langue": langue, "version_datee": a["version_datee"]} for a in gardes]

    if not gardes:
        return {
            "reponse_courte": "Les articles du corpus qui traitent de cette question ne sont pas en vigueur à cette date.",
            "explication": "; ".join(f"{e['article']} : {e['raison']} {e.get('date_abrogation') or ''}" for e in ecartes),
            "citations": [], "confiance": "faible", "limites": ["Aucun article applicable à la date."],
            "refus": False, "trace": trace, "appels_llm": 0, "cache": False,
            "articles_trouves": trouves, "versions": [], "verification": None,
        }

    # 4. Calcul d'ancienneté en code + hiérarchie + écarts AR/FR
    duree = calcul_anciennete(question)
    if duree:
        trace.append({"texte": "Ancienneté calculée en code", "ok": "erreur" not in duree,
                      "detail": f"{duree.get('annees')} an(s), {duree.get('mois')} mois, {duree.get('jours')} jour(s)"
                      if "erreur" not in duree else duree["erreur"]})
    hierarchie = hierarchie_textes(gardes)
    ecarts = find_relevant_discrepancies({a["article"].split("/art:")[1] for a in gardes})

    # 5. LLM en JSON (avec cache)
       # Dans le prompt : la date seulement si l'utilisateur l'a donnée. Sinon « aujourd'hui »,
    # pour que la clé de cache ne change pas chaque jour (les versions restent choisies à la date du jour).
    date_prompt = date or date_question or "aujourd'hui (date non précisée)"
    prompt = construire_prompt_libre(question, date_prompt, langue, gardes, ecartes, duree, hierarchie, ecarts)
    donnees, appels, cache_hit = appeler_llm_libre(prompt, gardes, force=force)
    trace.append({"texte": "Réponse du LLM", "ok": True,
                  "detail": f"{appels} appel(s), cache : {'oui' if cache_hit else 'non'}"})

      # 6. Vérification des citations (et des articles mentionnés dans le texte)
    verification = verifier_citations(
        donnees.get("citations", []),
        [a["article"] for a in gardes],
        date_reference,
        langue,
        textes=[donnees.get("reponse_courte", ""), donnees.get("explication", "")],
    )
    trace.append({"texte": "Vérification des citations", "ok": verification["ok"],
                  "detail": f"{len(verification['citations_gardees'])} gardée(s), "
                            f"{len(verification['citations_rejetees'])} rejetée(s)"})
    return {
        "reponse_courte": donnees.get("reponse_courte", ""),
        "explication": donnees.get("explication", ""),
                "citations": [{"article": a, "date": date_reference} for a in verification["citations_gardees"]],
        "confiance": donnees.get("confiance", ""),
        "limites": nettoyer_limites(list(donnees.get("limites", [])) + verification["limites"] + limites_date),
        "refus": False,
        "trace": trace,
        "appels_llm": appels,
        "cache": cache_hit,
        "articles_trouves": trouves,
        "versions": versions,
        "verification": verification,
    }

def main():
    parser = argparse.ArgumentParser(
        description="Générer une réponse RAG pour les questions d'évaluation."
    )

    parser.add_argument(
        "question_id",
        nargs="?",
        default="KARIM",
        choices=QUESTION_IDS,
        help="Identifiant : KARIM, CQ4-CQ9, Q21, Q25 ou Q28.",
    )

    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
    )

    parser.add_argument(
        "--out",
        default=None,
        help="Chemin du rapport de sortie.",
    )

    parser.add_argument(
        "--force",
        action="store_true",
        help="Ignorer le cache et appeler le modèle.",
    )

    args = parser.parse_args()

    result = repondre(
        question_id=args.question_id,
        model=args.model,
        force=args.force,
    )

    if args.out:
        output = Path(args.out)
    elif args.question_id == "KARIM":
        output = DEFAULT_OUTPUT
    else:
        output = ROOT / "docs" / f"reponse_{args.question_id.lower()}.md"

    write_report(
        output,
        result,
        args.model,
    )


if __name__ == "__main__":
    main()

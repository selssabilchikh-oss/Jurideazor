"""Vérification des réponses (obligatoire dans le cahier des charges).

Pour chaque article cité par le LLM, on vérifie :
1. qu'il existe dans le corpus (nœud Article du graphe) ;
2. qu'il fait partie des articles envoyés au LLM ;
3. que sa version est en vigueur à la date de référence ;
4. qu'il n'est pas abrogé à cette date.

Une citation qui échoue à 1, 2 ou 4 est rejetée (retirée de la réponse).
Une version non datée (3) est gardée mais signalée dans les limites.
"""
from src.reasoning.regles import charger_graphe, est_abroge, version_en_vigueur

import re

# « article 36 », « art. 87 bis », « articles 8 », « المادة 22 », « المادة 87 مكرر »
MENTION_ARTICLE = re.compile(
        r"(?:\barticles?|\bart\.|ماد[ةه]|مواد)\s*(\d+(?:-\d+)?(?:\s*(?:bis|مكرر))?)",
    flags=re.IGNORECASE,
)


def articles_mentionnes(textes):
    """Numéros d'articles écrits dans le texte de la réponse (ex. {'36', '87 bis'})."""
    numeros = set()
    for texte in textes:
        for m in MENTION_ARTICLE.finditer(texte or ""):
            numeros.add(re.sub(r"\s+", " ", m.group(1)).replace("مكرر", "bis").strip().lower())
    return numeros

def verifier_citations(citations, articles_envoyes, date_reference, langue="fr", textes=None):
    noeuds, _ = charger_graphe()
    envoyes = set(articles_envoyes)
    details, gardees, rejetees, limites = [], [], [], []

    for article_id in citations:
        controle = {
            "article": article_id,
            "existe": noeuds.get(article_id, {}).get("classe") == "Article",
            "envoye_au_llm": article_id in envoyes,
        }
        version = version_en_vigueur(article_id, date_reference, langue=langue)
        controle["version_en_vigueur"] = version.get("statut") == "version_disponible"
        controle["abroge"] = bool(est_abroge(article_id, date_reference).get("abroge"))

        controle["ok"] = controle["existe"] and controle["envoye_au_llm"] and not controle["abroge"]
        details.append(controle)

        if controle["ok"]:
            gardees.append(article_id)
            if not controle["version_en_vigueur"]:
                limites.append(f"{article_id} : version non datée (pas d'entrée dans versions.json), "
                               "la version en vigueur à la date n'a pas pu être vérifiée.")
        else:
            rejetees.append(article_id)

        # 5. Le texte de la réponse ne doit pas parler d'un article qui n'est pas cité et vérifié
    cites = {a.split("/art:")[1].lower() for a in gardees}
    non_citees = sorted(articles_mentionnes(textes or []) - cites)
    for numero in non_citees:
        limites.append(f"Le texte de la réponse mentionne l'article {numero}, "
                       "qui ne fait pas partie des citations vérifiées.")
    return {
        "ok": not rejetees and not non_citees,
        "mentions_non_citees": non_citees,
        "citations_gardees": gardees,
        "citations_rejetees": rejetees,
        "limites": limites,
        "details": details,
    }
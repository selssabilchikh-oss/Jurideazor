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

# Un numéro d'article : 8, 73-5, 87 bis, 56 bis 1, 87 مكرر
NUMERO = r"\d+(?:-\d+)?(?:\s*(?:bis|ter|quater|مكرر)(?:\s*\d+)?)?"
# Séparateurs dans une liste de numéros : « , » « et » « à » « au » « و » « إلى »
SEPARATEUR = r"\s*(?:,|،|\bet\b|\bà\b|\bau\b|إلى|الى|و)\s*"
INTERVALLE = re.compile(r"^\s*(?:à|au|إلى|الى)\s*$", re.IGNORECASE)

# « article 36 », « articles 8, 9 et 10 », « art. 73-2 à 73-4 », « المادة 22 », « للمواد 33 و35 »
MENTION_ARTICLE = re.compile(
    r"(?:\barticles?\b|\bart\.|ماد[ةه]|مواد)\s*(" + NUMERO + r"(?:" + SEPARATEUR + NUMERO + r")*)",
    flags=re.IGNORECASE,
)

# Ce qui suit la liste dit à quel texte appartient l'article.
LOI_90_11 = re.compile(
    r"^\s*,?\s*(?:de la présente loi|de la loi(?: n°)?\s*90-11|من هذا القانون|"
    r"من القانون(?: رقم)?\s*(?:90-11|11-90))",
    flags=re.IGNORECASE,
)
AUTRE_TEXTE = re.compile(
    r"^\s*,?\s*(?:de la loi de finances|de l['’]ordonnance|du décret|de la constitution|"
    r"من قانون المالية|من الأمر|من الامر|من المرسوم|من الدستور)",
    flags=re.IGNORECASE,
)


def _normaliser(numero):
    return re.sub(r"\s+", " ", numero.replace("مكرر", "bis")).strip().lower()


def _cle_tri(numero):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", numero)]


def _numeros_de_liste(liste):
    """« 8, 9 et 10 » -> 8, 9, 10 ; « 73-2 à 73-4 » -> 73-2, 73-3, 73-4 ; « 22 à 26 » -> 22 ... 26."""
    morceaux = re.split(r"(" + SEPARATEUR + r")", liste)
    numeros = [_normaliser(n) for n in morceaux[0::2] if n.strip()]
    separateurs = morceaux[1::2]
    resultat = list(numeros)
    for i, sep in enumerate(separateurs[: len(numeros) - 1]):
        if not INTERVALLE.match(sep):
            continue
        a, b = numeros[i], numeros[i + 1]
        if a.isdigit() and b.isdigit() and 0 < int(b) - int(a) <= 30:
            resultat += [str(n) for n in range(int(a) + 1, int(b))]
        elif re.fullmatch(r"\d+-\d+", a) and re.fullmatch(r"\d+-\d+", b) and a.split("-")[0] == b.split("-")[0]:
            base, x, y = a.split("-")[0], int(a.split("-")[1]), int(b.split("-")[1])
            if 0 < y - x <= 30:
                resultat += [f"{base}-{n}" for n in range(x + 1, y)]
    return resultat


def articles_mentionnes(textes):
    """Articles écrits dans le texte de la réponse.

    Renvoie (numeros_90_11, autres) :
    - numeros_90_11 : numéros rattachés à la loi 90-11 (sans référence, ou « de la loi 90-11 ») ;
    - autres : mentions d'un article d'un autre texte (loi de finances, ordonnance, décret,
      Constitution…), ignorées pour la comparaison avec la loi 90-11.
    """
    numeros, autres = set(), []
    for texte in textes:
        texte = texte or ""
        for m in MENTION_ARTICLE.finditer(texte):
            suite = texte[m.end(): m.end() + 60]
            if AUTRE_TEXTE.match(suite) and not LOI_90_11.match(suite):
                autres.append(texte[m.start(): m.end() + 30].strip())
                continue
            numeros.update(_numeros_de_liste(m.group(1)))
    return numeros, autres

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

            # 5. Le texte de la réponse ne doit pas parler d'un article de la loi 90-11 non cité et vérifié
    mentions, autres = articles_mentionnes(textes or [])
    cites = {a.split("/art:")[1].lower() for a in gardees if a.startswith("loi:90-11/")}
    non_citees = sorted(mentions - cites, key=_cle_tri)
    for numero in non_citees:
        limites.append(f"Le texte de la réponse mentionne l'article {numero}, "
                       "qui ne fait pas partie des citations vérifiées.")
    return {
        "ok": not rejetees and not non_citees,
        "mentions_non_citees": non_citees,
        "mentions_autres_textes": autres,
        "citations_gardees": gardees,
        "citations_rejetees": rejetees,
        "limites": limites,
        "details": details,
    }
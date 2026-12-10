"""Tests de la question libre (sans appel au LLM)."""
from src.rag.repondre import calcul_anciennete, chercher_articles, preparer_articles
from src.rag.verifier import verifier_citations


def test_refus_hors_corpus():
    assert chercher_articles("Quelle est la durée du préavis en France ?") == []


def test_recherche_periode_essai():
    articles = [a["article"] for a in chercher_articles("Quelle est la durée de la période d'essai ?")]
    assert articles[0] == "loi:90-11/art:18"
    assert len(articles) == len(set(articles))  # pas de doublon FR/AR


def test_article_abroge_ecarte_selon_la_date():
    gardes, _ = preparer_articles([{"article": "loi:90-11/art:22"}], "1995-06-01")
    assert [a["article"] for a in gardes] == ["loi:90-11/art:22"]
    gardes, ecartes = preparer_articles([{"article": "loi:90-11/art:22"}], "2020-06-01")
    assert gardes == [] and ecartes[0]["date_abrogation"] == "1997-03-12"


def test_anciennete_calculee_en_code():
    duree = calcul_anciennete("J'ai travaillé du 01/03/2018 au 15/07/2021.")
    assert (duree["annees"], duree["mois"], duree["jours"]) == (3, 4, 14)
    assert calcul_anciennete("Quelle est la durée légale du travail ?") is None


def test_verification_rejette_article_invente_et_abroge():
    r = verifier_citations(["loi:90-11/art:18", "loi:90-11/art:999", "loi:90-11/art:22"],
                           ["loi:90-11/art:18", "loi:90-11/art:22"], "2020-06-01")
    assert r["citations_gardees"] == ["loi:90-11/art:18"]
    assert set(r["citations_rejetees"]) == {"loi:90-11/art:999", "loi:90-11/art:22"}
def test_chercher_articles_combine_bm25_semantique(monkeypatch):
    import sys
    from types import ModuleType
    from src.rag.repondre import TEXTES_IDS

    texte = next(iter(TEXTES_IDS))
    resultats_semantiques = []
    resultats_bm25 = []

    module_semantique = ModuleType("src.search.semantic")
    module_bm25 = ModuleType("src.search.bm25")

    module_semantique.search = (
        lambda question, k, seuil: resultats_semantiques
    )
    module_bm25.search = (
        lambda question, k, seuil: resultats_bm25
    )

    monkeypatch.setitem(sys.modules, "src.search.semantic", module_semantique)
    monkeypatch.setitem(sys.modules, "src.search.bm25", module_bm25)

    # Cas 1 : les deux méthodes refusent -> résultat vide
    assert chercher_articles("question hors corpus") == []

    # Cas 2 : Semantic trouve, BM25 ne trouve rien
    resultats_semantiques[:] = [(texte, "18", 0.8)]
    articles = chercher_articles("question test")
    assert articles[0]["article"] == f"{TEXTES_IDS[texte]}/art:18"

    # Cas 3 : Semantic ne trouve rien, BM25 trouve
    resultats_semantiques.clear()
    resultats_bm25[:] = [(texte, "22", 30.0)]
    articles = chercher_articles("question test")
    assert articles[0]["article"] == f"{TEXTES_IDS[texte]}/art:22"

    # Cas 4 : les deux trouvent, sans doublon
    resultats_semantiques[:] = [(texte, "18", 0.8)]
    resultats_bm25[:] = [
        (texte, "18", 30.0),
        (texte, "22", 25.0)
    ]
    articles = chercher_articles("question test")
    ids = [a["article"] for a in articles]

    assert ids == [
        f"{TEXTES_IDS[texte]}/art:18",
        f"{TEXTES_IDS[texte]}/art:22"
    ]
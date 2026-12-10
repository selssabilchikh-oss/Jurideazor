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
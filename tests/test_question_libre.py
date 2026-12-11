"""Tests de la question libre (sans appel au LLM)."""
from src.rag.repondre import calcul_anciennete, chercher_articles, preparer_articles, question_hors_juridiction_algerienne
from src.rag.verifier import verifier_citations


def test_question_droit_francais_hors_juridiction():
    assert question_hors_juridiction_algerienne(
        "Quelle est la durée du préavis en France ?"
    ) is True


def test_comparaison_algerie_france_non_rejetee():
    assert question_hors_juridiction_algerienne(
        "Compare la durée du préavis en France et en Algérie."
    ) is False


def test_question_droit_algerien_non_rejetee():
    assert question_hors_juridiction_algerienne(
        "Quelle est la durée légale du travail en Algérie ?"
    ) is False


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
    module_semantique.THRESHOLD = 0.525
    module_bm25 = ModuleType("src.search.bm25")
    module_bm25._langue = lambda question: "fr"
    module_bm25.SEUIL_COMBINE = {"fr": 9.5, "ar": 10.0}

    module_semantique.search = (
        lambda question, k, seuil: resultats_semantiques
    )
    module_bm25.search = (
        lambda question, k, seuil: resultats_bm25
    )

    monkeypatch.setitem(sys.modules, "src.search.semantic", module_semantique)
    monkeypatch.setitem(sys.modules, "src.search.bm25", module_bm25)

    # Cas 1 : les deux moteurs ne trouvent rien
    assert chercher_articles("question hors corpus") == []

    # Cas 2 : Semantic accepte avec un score fort, BM25 ne trouve rien
    resultats_semantiques[:] = [(texte, "18", 0.8)]
    resultats_bm25.clear()
    articles = chercher_articles("question test")
    assert articles == [{"article": f"{TEXTES_IDS[texte]}/art:18", "score": 0.8}]

    # Cas 3 : BM25 accepte, mais Semantic refuse
    resultats_semantiques.clear()
    resultats_bm25[:] = [(texte, "22", 30.0)]
    assert chercher_articles("question test") == []

    # Cas 4 : les deux moteurs acceptent, sans doublon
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


def test_chercher_articles_un_moteur_en_panne_et_autre_refuse(monkeypatch):
    import sys
    from types import ModuleType

    module_semantique = ModuleType("src.search.semantic")
    module_semantique.THRESHOLD = 0.525
    module_bm25 = ModuleType("src.search.bm25")
    module_bm25._langue = lambda question: "fr"
    module_bm25.SEUIL_COMBINE = {"fr": 9.5, "ar": 10.0}
    def moteur_en_panne(*args, **kwargs):
        raise RuntimeError("Moteur indisponible")

    module_semantique.search = moteur_en_panne
    module_bm25.search = lambda *args, **kwargs: []

    monkeypatch.setitem(sys.modules, "src.search.semantic", module_semantique)
    monkeypatch.setitem(sys.modules, "src.search.bm25", module_bm25)

    assert chercher_articles("question hors corpus") == []


def test_chercher_articles_deux_moteurs_en_panne(monkeypatch):
    import sys
    from types import ModuleType

    module_semantique = ModuleType("src.search.semantic")
    module_semantique.THRESHOLD = 0.525
    module_bm25 = ModuleType("src.search.bm25")

    def moteur_en_panne(*args, **kwargs):
        raise RuntimeError("Moteur indisponible")

    module_semantique.search = moteur_en_panne
    module_bm25.search = moteur_en_panne

    monkeypatch.setitem(sys.modules, "src.search.semantic", module_semantique)
    monkeypatch.setitem(sys.modules, "src.search.bm25", module_bm25)

    import pytest
    with pytest.raises(RuntimeError, match="aucun moteur disponible"):
        chercher_articles("question test")

import json

import src.rag.repondre as moteur


def faux_llm(reponse):
    """Remplace l'appel au LLM par une réponse fixe (aucun appel réel)."""
    def generate_answer(model, prompt, force=False, question_id="LIBRE"):
        return reponse, 0, True, None
    return generate_answer


def test_citation_inventee_et_mention_non_citee(monkeypatch):
    reponse = json.dumps({
        "reponse_courte": "Six (6) mois.",
        "explication": "Selon l'article 18, et aussi l'article 36.",
        "citations": ["loi:90-11/art:18", "loi:90-11/art:999"],
        "confiance": "élevée",
        "limites": ["Aucune limitation particulière."],
    })
    monkeypatch.setattr(moteur, "chercher_articles", lambda question: [{"article": "loi:90-11/art:18", "score": 1.0}])
    monkeypatch.setattr(moteur, "generate_answer", faux_llm(reponse))
    r = moteur.repondre_question("Quelle est la durée de la période d'essai ?", date="2024-01-01")

    assert "loi:90-11/art:999" in r["verification"]["citations_rejetees"]   # point 1
    assert "36" in r["verification"]["mentions_non_citees"]                  # point 2
    assert r["verification"]["ok"] is False
    assert r["citations"] == [{"article": "loi:90-11/art:18", "date": "2024-01-01"}]  # point 4
    assert "Aucune limitation particulière." not in r["limites"]            # point 4


def test_json_invalide_confiance_faible(monkeypatch):
    monkeypatch.setattr(moteur, "chercher_articles", lambda question: [{"article": "loi:90-11/art:18", "score": 1.0}])
    monkeypatch.setattr(moteur, "generate_answer", faux_llm("Désolé, je ne peux pas répondre."))
    r = moteur.repondre_question("Quelle est la durée de la période d'essai ?", date="2024-01-01")
    assert r["confiance"] == "faible"                                        # point 3
    assert r["citations"] == []

from src.rag.verifier import articles_mentionnes


def test_liste_de_numeros_apres_articles():
    r = verifier_citations(["loi:90-11/art:8"], ["loi:90-11/art:8"], "2024-01-01",
                           textes=["Selon les articles 8, 9 et 10, le contrat est écrit."])
    assert {"9", "10"} <= set(r["mentions_non_citees"])
    assert "8" not in r["mentions_non_citees"]


def test_intervalle_73_2_a_73_4():
    numeros, _ = articles_mentionnes(["Voir les art. 73-2 à 73-4."])
    assert {"73-2", "73-3", "73-4"} <= numeros


def test_liste_en_arabe():
    r = verifier_citations(["loi:90-11/art:33"], ["loi:90-11/art:33"], "2024-01-01",
                           textes=["وفقا للمواد 33 و35 من القانون 90-11"])
    assert "35" in r["mentions_non_citees"]
    assert "33" not in r["mentions_non_citees"]


def test_article_d_un_autre_texte_ignore():
    r = verifier_citations([], [], "2024-01-01",
                           textes=["L'article 90 de la loi de finances 2015 abroge l'article 87 bis."])
    assert "90" not in r["mentions_non_citees"]       # article de la loi de finances
    assert "87 bis" in r["mentions_non_citees"]       # article de la loi 90-11, non cité

from datetime import datetime


def test_meme_question_sans_date_meme_cle_de_cache(monkeypatch):
    """Deux jours différents, même question sans date -> même prompt, donc même clé de cache."""
    prompts = []

    def generate_answer(model, prompt, force=False, question_id="LIBRE"):
        prompts.append(prompt)
        return '{"reponse_courte": "", "explication": "", "citations": [], "confiance": "faible", "limites": []}', 0, True, None

    class FauxDatetime(datetime):
        jour = "2026-12-10"

        @classmethod
        def now(cls, tz=None):
            return datetime.fromisoformat(cls.jour + "T12:00:00")

    monkeypatch.setattr(moteur, "chercher_articles", lambda question: [{"article": "loi:90-11/art:18", "score": 1.0}])
    monkeypatch.setattr(moteur, "generate_answer", generate_answer)
    monkeypatch.setattr(moteur, "datetime", FauxDatetime)

    moteur.repondre_question("Quelle est la durée de la période d'essai ?")
    FauxDatetime.jour = "2026-12-11"
    moteur.repondre_question("Quelle est la durée de la période d'essai ?")

    assert len(prompts) == 2 and prompts[0] == prompts[1]
    assert "aujourd'hui" in prompts[0]

from src.rag.repondre import date_de_la_question


def test_date_de_la_question():
    assert date_de_la_question("En 2010, le SNMG comprenait-il les primes ?") == "2010-06-01"   # Q23
    assert date_de_la_question("En 1995, quelle était la limite des heures supplémentaires ?") == "1995-06-01"  # Q31
    assert date_de_la_question("En mars 1995, dans quels cas un CDD ?") == "1995-03-01"
    assert date_de_la_question("في سنة 1996، ما هي المدة القانونية للعمل؟") == "1996-06-01"
    assert date_de_la_question("Au 15/03/2010, quel était le préavis ?") == "2010-03-15"
    assert date_de_la_question("Quelle est la durée de la période d'essai ?") is None


def faux_llm_qui_note(prompts, article="loi:90-11/art:22"):
    def generate_answer(model, prompt, force=False, question_id="LIBRE"):
        prompts.append(prompt)
        return (f'{{"reponse_courte": "", "explication": "", "citations": ["{article}"], '
                '"confiance": "moyenne", "limites": []}'), 0, True, None
    return generate_answer


def test_repondre_question_utilise_la_date_de_la_question(monkeypatch):
    prompts = []
    monkeypatch.setattr(moteur, "chercher_articles", lambda question: [{"article": "loi:90-11/art:22", "score": 1.0}])
    monkeypatch.setattr(moteur, "generate_answer", faux_llm_qui_note(prompts))
    r = moteur.repondre_question("En 1995, quelle était la durée légale hebdomadaire du travail ?")
    assert "DATE DE RÉFÉRENCE : 1995-06-01" in prompts[0]
    assert r["citations"] and all(c["date"] == "1995-06-01" for c in r["citations"])
    assert not any("date du jour" in l for l in r["limites"])


def test_sans_date_limite_date_du_jour(monkeypatch):
    prompts = []
    monkeypatch.setattr(moteur, "chercher_articles", lambda question: [{"article": "loi:90-11/art:18", "score": 1.0}])
    monkeypatch.setattr(moteur, "generate_answer", faux_llm_qui_note(prompts, article="loi:90-11/art:18"))
    r = moteur.repondre_question("Quelle est la durée légale hebdomadaire du travail ?")
    assert any("date du jour" in l for l in r["limites"])
    assert r["refus"] is False


def test_date_d_un_texte_ignoree():
    # La date qui suit « loi … du », « ordonnance … du » ou « المؤرخ في » est celle du texte.
    assert date_de_la_question("Que dit la loi 90-11 du 21 avril 1990 sur le repos ?") is None
    assert date_de_la_question("Que prévoit l'ordonnance 96-21 du 9 juillet 1996 ?") is None
    assert date_de_la_question("ما تنص عليه المادة 18 من القانون رقم 90-11 المؤرخ في 21 أبريل 1990 ؟") is None
    # La date des faits reste trouvée à côté d'une date de texte.
    assert date_de_la_question("Selon la loi 90-11 du 21 avril 1990, en 1995 quelle était la durée du travail ?") == "1995-06-01"


def test_limite_annee_seule(monkeypatch):
    prompts = []
    monkeypatch.setattr(moteur, "chercher_articles", lambda question: [{"article": "loi:90-11/art:22", "score": 1.0}])
    monkeypatch.setattr(moteur, "generate_answer", faux_llm_qui_note(prompts))
    r = moteur.repondre_question("En 1995, quelle était la durée légale hebdomadaire du travail ?")
    assert any("Année seule" in l and "1er juin 1995" in l for l in r["limites"])
    assert r["refus"] is False


def test_limite_plusieurs_dates(monkeypatch):
    prompts = []
    monkeypatch.setattr(moteur, "generate_answer", faux_llm_qui_note(prompts))
    r = moteur.repondre_question(
        "Embauché le 01/03/1995 et licencié le 01/07/1998, quelle était la durée légale hebdomadaire du travail ?")
    # La dernière date est retenue (en 1998, l'art. 22 est déjà abrogé : sa citation est rejetée).
    assert r["trace"][0]["texte"] == "Date de référence : 1998-07-01"
    assert any("Plusieurs dates" in l and "01/07/1998" in l for l in r["limites"])
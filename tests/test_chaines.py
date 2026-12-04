import unittest

from src.reasoning.chaines import (
    charger_donnees,
    versions_a_date,
    question_competence,
    chaine_karim,
)


class TestQuestionsCompetence(unittest.TestCase):
    def test_q4_decrets_application(self):
        resultat = question_competence("Q4")
        self.assertEqual(resultat["statut"], "preuve_trouvee")
        self.assertEqual(resultat["nombre_preuves"], 4)

    def test_q5_articles_preavis(self):
        resultat = question_competence("Q5")
        self.assertEqual(resultat["statut"], "preuve_trouvee")
        self.assertGreater(resultat["nombre_preuves"], 0)

    def test_q6_renvois_article_73(self):
        resultat = question_competence("Q6")
        self.assertEqual(resultat["statut"], "preuve_trouvee")
        self.assertEqual(resultat["nombre_preuves"], 2)

    def test_q7_abrogation_article_87_bis(self):
        resultat = question_competence("Q7")
        self.assertEqual(resultat["statut_article_dans_graphe"], "abrogé")
        self.assertEqual(resultat["abrogations"][0]["texte_ou_article"], "lf:2015/art:90")

    def test_q8_version_arabe_relue(self):
        resultat = question_competence("Q8")
        self.assertEqual(resultat["statut"], "preuve_trouvee")
        self.assertTrue(all(v["relu"] for v in resultat["preuves"]))

    def test_q9_absence_relation_signalee_sans_conclusion_negative(self):
        resultat = question_competence("Q9")
        self.assertEqual(resultat["statut"], "relation_absente_du_graphe")
        self.assertIn("relation", resultat["limite"])
        self.assertEqual(resultat["candidats_par_contenu_hors_chemin_ontologique"][0]["numero"], "70")

    def test_question_inconnue(self):
        with self.assertRaises(ValueError):
            question_competence("Q10")


class TestVersionsEtKarim(unittest.TestCase):
    def test_version_article_12_en_1995(self):
        _, _, versions = charger_donnees()
        resultat = versions_a_date("loi:90-11/art:12", "1995-03-01", versions)
        self.assertEqual({v["langue"] for v in resultat}, {"fr", "ar"})
        self.assertTrue(all(v["date_fin"] == "1996-07-10" for v in resultat))

    def test_version_article_12_en_1998(self):
        _, _, versions = charger_donnees()
        resultat = versions_a_date("loi:90-11/art:12", "1998-07-01", versions)
        self.assertEqual({v["langue"] for v in resultat}, {"fr", "ar"})
        self.assertTrue(all(v["date_debut"] == "1996-07-10" for v in resultat))

    def test_chaine_karim_anciennete_et_limites(self):
        resultat = chaine_karim()
        self.assertEqual(resultat["etapes"][0]["resultat"]["anciennete"],
                         {"annees": 3, "mois": 4, "jours": 0})
        self.assertEqual(resultat["etapes"][3]["resultat"],
                         {"annees": 3, "mois": 4, "jours": 0})
        self.assertIn("ne permet pas", resultat["conclusion"])


if __name__ == "__main__":
    unittest.main()

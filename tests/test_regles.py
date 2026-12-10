
import unittest

from src.reasoning.regles import (
    version_en_vigueur,
    est_abroge,
    texte_prevaut,
    anciennete
)


class TestVersionEnVigueur(unittest.TestCase):

    def test_article_12_avant_modification(self):
        resultat = version_en_vigueur(
            "loi:90-11/art:12",
            "1995-03-01"
        )

        self.assertEqual(resultat["statut"], "version_disponible")
        self.assertEqual(resultat["langue"], "fr")
        self.assertEqual(resultat["texte_source"], "loi:90-11")
        self.assertIsNotNone(resultat["contenu"])

    def test_article_12_apres_modification(self):
        resultat = version_en_vigueur(
            "loi:90-11/art:12",
            "1998-07-01"
        )

        self.assertEqual(resultat["statut"], "version_disponible")
        self.assertEqual(
            resultat["texte_source"],
            "ord:96-21/art:2"
        )
        self.assertEqual(
            resultat["derniere_modification"]["date"],
            "1996-07-09"
        )

    def test_article_12_au_01_aout_1996(self):
        resultat = version_en_vigueur(
            "loi:90-11/art:12",
            "1996-08-01"
        )

        self.assertEqual(resultat["statut"], "version_disponible")
        self.assertEqual(
            resultat["texte_source"],
            "ord:96-21/art:2"
        )

    def test_article_12_version_arabe(self):
        resultat = version_en_vigueur(
            "loi:90-11/art:12",
            "1995-03-01",
            langue="ar"
        )

        self.assertEqual(resultat["statut"], "version_disponible")
        self.assertEqual(resultat["langue"], "ar")

    def test_article_22_avant_entree_en_vigueur_abrogation(self):
        resultat = version_en_vigueur(
            "loi:90-11/art:22",
            "1997-02-01"
        )

        self.assertEqual(resultat["statut"], "version_disponible")
        self.assertEqual(resultat["texte_source"], "loi:90-11")
        self.assertEqual(resultat["date_fin"], "1997-03-12")

    def test_article_inexistant(self):
        resultat = version_en_vigueur(
            "article:inexistant",
            "1998-01-01"
        )

        self.assertEqual(resultat["statut"], "article_introuvable")



class TestEstAbroge(unittest.TestCase):

    def test_article_22_avant_date_signature(self):
        resultat = est_abroge(
            "loi:90-11/art:22",
            "1997-01-11"
        )

        self.assertFalse(resultat["abroge"])

    def test_article_22_avant_abrogation_fevrier(self):
        resultat = est_abroge(
            "loi:90-11/art:22",
            "1997-02-01"
        )

        self.assertFalse(resultat["abroge"])
        self.assertEqual(
            resultat["date_abrogation"],
            "1997-03-12"
        )

    def test_article_22_veille_abrogation(self):
        resultat = est_abroge(
            "loi:90-11/art:22",
            "1997-03-11"
        )

        self.assertFalse(resultat["abroge"])

    def test_article_22_date_entree_en_vigueur_abrogation(self):
        resultat = est_abroge(
            "loi:90-11/art:22",
            "1997-03-12"
        )

        self.assertTrue(resultat["abroge"])
        self.assertEqual(
            resultat["date_abrogation"],
            "1997-03-12"
        )
        self.assertEqual(
            resultat["source_abrogation"],
            "ord:97-03/art:8"
        )

    def test_article_22_apres_abrogation(self):
        resultat = est_abroge(
            "loi:90-11/art:22",
            "1997-04-01"
        )

        self.assertTrue(resultat["abroge"])

    def test_article_22_abroge_en_1998(self):
        resultat = est_abroge(
            "loi:90-11/art:22",
            "1998-07-01"
        )

        self.assertTrue(resultat["abroge"])

    def test_article_87_bis_avant_abrogation(self):
        resultat = est_abroge(
            "loi:90-11/art:87 bis",
            "2014-12-31"
        )

        self.assertFalse(resultat["abroge"])
        self.assertEqual(
            resultat["date_abrogation"],
            "2015-01-01"
        )

    def test_article_87_bis_apres_abrogation(self):
        resultat = est_abroge(
            "loi:90-11/art:87 bis",
            "2015-01-01"
        )

        self.assertTrue(resultat["abroge"])

    def test_article_72_abroge_depuis_date_graph(self):
        resultat = est_abroge(
            "loi:90-11/art:72",
            "1994-05-26"
        )

        self.assertTrue(resultat["abroge"])
        self.assertEqual(
            resultat["date_abrogation"],
            "1994-05-26"
        )
        self.assertEqual(
            resultat["origine_date"],
            "graphe (date de signature)"

        )

    def test_articles_23_a_26_fallback_date_graph(self):
        for numero in range(23, 27):
            with self.subTest(article=numero):
                resultat = est_abroge(
                    f"loi:90-11/art:{numero}",
                    "1997-01-11"
                )

                self.assertTrue(resultat["abroge"])
                self.assertEqual(
                    resultat["date_abrogation"],
                    "1997-01-11"
                )
                self.assertEqual(
                    resultat["origine_date"],
                    "graphe (date de signature)"
                )



class TestTextePrevaut(unittest.TestCase):

    def test_constitution_prevaut_sur_loi(self):
        resultat = texte_prevaut(
            "const:2020",
            "loi:90-11"
        )

        self.assertEqual(resultat["statut"], "texte_a")

    def test_loi_prevaut_sur_decret(self):
        resultat = texte_prevaut(
            "loi:90-11",
            "de:90-290"
        )

        self.assertEqual(resultat["statut"], "texte_a")

    def test_meme_rang_indetermine(self):
        resultat = texte_prevaut(
            "loi:90-11",
            "loi:22-16"
        )

        self.assertEqual(resultat["statut"], "indetermine")


class TestAnciennete(unittest.TestCase):

    def test_duree_normale(self):
        resultat = anciennete(
            "2020-01-15",
            "2023-04-20"
        )

        self.assertEqual(
            resultat,
            {"annees": 3, "mois": 3, "jours": 5}
        )

    def test_fin_de_mois(self):
        resultat = anciennete(
            "2023-01-31",
            "2023-03-01"
        )

        self.assertEqual(
            resultat,
            {"annees": 0, "mois": 1, "jours": 1}
        )

    def test_annee_bissextile(self):
        resultat = anciennete(
            "2020-02-29",
            "2021-03-01"
        )

        self.assertEqual(
            resultat,
            {"annees": 1, "mois": 0, "jours": 1}
        )

    def test_date_fin_avant_debut(self):
        with self.assertRaises(ValueError):
            anciennete(
                "2024-01-01",
                "2023-01-01"
            )


if __name__ == "__main__":
    unittest.main()

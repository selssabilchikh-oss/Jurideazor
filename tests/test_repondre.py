import unittest
from unittest.mock import patch

from src.rag.repondre import (
    QUESTION_IDS,
    build_prompt,
    collect_article_numbers,
    find_relevant_discrepancies,
    repondre,
)


class TestCollectArticleNumbers(unittest.TestCase):
    def test_only_law_90_11_articles(self):
        data = {
            "a": "loi:90-11/art:12",
            "b": "ord:96-21/art:2",
            "c": "loi:90-11/art:87 bis",
            "d": "loi:90-11/art:73-5",
        }
        self.assertEqual(
            collect_article_numbers(data),
            {"12", "87 bis", "73-5"},
        )


class TestRepondre(unittest.TestCase):
    def test_all_ten_questions(self):
        def fake_generate_answer(model, prompt, force=False, question_id="KARIM"):
            return f"Simulation {question_id}", 0, True, "cache-test"

        with patch(
            "src.rag.repondre.generate_answer",
            side_effect=fake_generate_answer,
        ):
            for question_id in QUESTION_IDS:
                with self.subTest(question_id=question_id):
                    result = repondre(question_id)

                    prompt = build_prompt(
                        result["chain"],
                        result["discrepancies"],
                        question_id,
                        result["question"],
                        result["langue"],
                    )

                    self.assertEqual(result["question_id"], question_id)
                    for label in ("a)", "b)", "c)", "d)"):
                        self.assertIn(label, prompt)

                    expected_language = "ar" if question_id == "Q25" else "fr"
                    self.assertEqual(result["langue"], expected_language)

    def test_unknown_question(self):
        with self.assertRaises(ValueError):
            repondre("UNKNOWN")


if __name__ == "__main__":
    unittest.main()

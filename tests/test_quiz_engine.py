"""Unit test untuk memverifikasi bank soal dan logika penilaian kuis."""

from collections import Counter
import unittest

from src.models import UserAnswer
from src.question_bank import (
    build_quiz_set,
    get_categories,
    get_difficulties,
    load_questions,
    shuffle_question_options,
)
from src.quiz_engine import calculate_points, compute_quiz_result, evaluate_grade


class TestQuestionBank(unittest.TestCase):
    def setUp(self) -> None:
        self.questions = load_questions()

    def test_load_questions_balanced_75(self) -> None:
        self.assertGreaterEqual(len(self.questions), 75)
        ids = [q.id for q in self.questions]
        self.assertEqual(len(ids), len(set(ids)))

        cat_counts = Counter(q.category for q in self.questions)
        self.assertEqual(len(cat_counts), 5)
        for cat, count in cat_counts.items():
            self.assertEqual(count, 15, f"Kategori {cat} harus berisi 15 soal")

        for q in self.questions:
            self.assertEqual(len(q.options), 4)
            self.assertIn(q.answer_index, range(4))
            self.assertTrue(q.explanation)

    def test_categories_and_difficulties(self) -> None:
        categories = get_categories(self.questions)
        difficulties = get_difficulties(self.questions)
        self.assertEqual(len(categories), 5)
        self.assertEqual(difficulties, ["Mudah", "Menengah", "Sulit"])

    def test_shuffle_options_preserves_correct_answer(self) -> None:
        original = self.questions[0]
        shuffled = shuffle_question_options(original)
        self.assertEqual(shuffled.correct_answer, original.correct_answer)
        self.assertEqual(set(shuffled.options), set(original.options))

    def test_build_quiz_set_filtering(self) -> None:
        filtered_cat = build_quiz_set(
            self.questions,
            category="Jaringan Komputer & Internet",
            difficulty="Semua Tingkat",
            num_questions=15,
            seed=42,
        )
        self.assertEqual(len(filtered_cat), 15)

        filtered_both = build_quiz_set(
            self.questions,
            category="Jaringan Komputer & Internet",
            difficulty="Mudah",
            num_questions=5,
            seed=42,
        )
        self.assertEqual(len(filtered_both), 5)
        for q in filtered_both:
            self.assertEqual(q.category, "Jaringan Komputer & Internet")
            self.assertEqual(q.difficulty, "Mudah")


class TestQuizEngine(unittest.TestCase):
    def test_calculate_points_with_streak(self) -> None:
        self.assertEqual(calculate_points("Mudah", False, 3), 0)
        self.assertEqual(calculate_points("Mudah", True, 1), 100)
        self.assertEqual(calculate_points("Mudah", True, 2), 125)
        self.assertEqual(calculate_points("Sulit", True, 5), 300)
        self.assertEqual(calculate_points("Sulit", True, 10), 300)

    def test_evaluate_grade(self) -> None:
        self.assertEqual(evaluate_grade(95)[0], "Arsitek Teknologi Informasi")
        self.assertEqual(evaluate_grade(80)[0], "Spesialis Sistem Andal")
        self.assertEqual(evaluate_grade(65)[0], "Praktisi TI Berkembang")
        self.assertEqual(evaluate_grade(45)[0], "Penjelajah Dasar TI")
        self.assertEqual(evaluate_grade(20)[0], "Pemula Semangat Belajar")

    def test_compute_quiz_result(self) -> None:
        questions = load_questions()[:4]
        answers = {
            questions[0].id: UserAnswer(questions[0].id, questions[0].answer_index, True, 100),
            questions[1].id: UserAnswer(questions[1].id, (questions[1].answer_index + 1) % 4, False, 0),
            questions[2].id: UserAnswer(questions[2].id, questions[2].answer_index, True, 150),
            questions[3].id: UserAnswer(questions[3].id, questions[3].answer_index, True, 175),
        }
        result = compute_quiz_result("Budi", questions, answers, best_streak=2)
        self.assertEqual(result.player_name, "Budi")
        self.assertEqual(result.correct_count, 3)
        self.assertEqual(result.total_questions, 4)
        self.assertEqual(result.total_score, 425)
        self.assertAlmostEqual(result.accuracy, 75.0)


if __name__ == "__main__":
    unittest.main()

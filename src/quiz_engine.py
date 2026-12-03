"""Logika inti penilaian, streak bonus, dan perhitungan hasil kuis."""

from typing import Dict, List, Tuple

from src.models import CategoryStat, Question, QuizResult, UserAnswer


BASE_POINTS_BY_DIFFICULTY: Dict[str, int] = {
    "Mudah": 100,
    "Menengah": 150,
    "Sulit": 200,
}

STREAK_BONUS_STEP = 25
MAX_STREAK_BONUS = 100


def calculate_points(difficulty: str, is_correct: bool, current_streak: int) -> int:
    """Menghitung poin untuk satu jawaban termasuk bonus streak."""
    if not is_correct:
        return 0
    base = BASE_POINTS_BY_DIFFICULTY.get(difficulty, 100)
    # Streak bonus aktif mulai jawaban benar beruntun ke-2
    bonus = min(max(0, current_streak - 1) * STREAK_BONUS_STEP, MAX_STREAK_BONUS)
    return base + bonus


def evaluate_grade(accuracy: float) -> Tuple[str, str]:
    """Menentukan gelar dan lencana berdasarkan persentase akurasi."""
    if accuracy >= 90:
        return "Arsitek Teknologi Informasi", "🏆"
    if accuracy >= 75:
        return "Spesialis Sistem Andal", "🥇"
    if accuracy >= 60:
        return "Praktisi TI Berkembang", "🥈"
    if accuracy >= 40:
        return "Penjelajah Dasar TI", "📘"
    return "Pemula Semangat Belajar", "🌱"


def compute_quiz_result(
    player_name: str,
    questions: List[Question],
    answers: Dict[str, UserAnswer],
    best_streak: int,
) -> QuizResult:
    """Menghitung statistik lengkap dan hasil akhir kuis."""
    total_questions = len(questions)
    correct_count = 0
    total_score = 0
    max_possible_score = 0
    category_stats: Dict[str, CategoryStat] = {}

    for idx, q in enumerate(questions):
        max_possible_score += BASE_POINTS_BY_DIFFICULTY.get(q.difficulty, 100) + min(
            idx * STREAK_BONUS_STEP, MAX_STREAK_BONUS
        )

        if q.category not in category_stats:
            category_stats[q.category] = CategoryStat(category=q.category)
        category_stats[q.category].total += 1

        ans = answers.get(q.id)
        if ans and ans.is_correct:
            correct_count += 1
            total_score += ans.points_earned
            category_stats[q.category].correct += 1

    accuracy = (correct_count / total_questions * 100.0) if total_questions > 0 else 0.0
    grade_title, grade_badge = evaluate_grade(accuracy)

    return QuizResult(
        player_name=player_name.strip() or "Peserta",
        total_questions=total_questions,
        correct_count=correct_count,
        total_score=total_score,
        max_possible_score=max_possible_score,
        best_streak=best_streak,
        accuracy=accuracy,
        grade_title=grade_title,
        grade_badge=grade_badge,
        category_stats=category_stats,
    )

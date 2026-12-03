"""Pengelola bank soal: memuat JSON, menyaring, dan mengacak soal."""

import json
import random
from pathlib import Path
from typing import List, Optional

from src.models import Question


DEFAULT_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "questions.json"


def load_questions(data_path: Optional[Path] = None) -> List[Question]:
    """Memuat seluruh soal dari file JSON ke dalam daftar objek Question."""
    path = data_path or DEFAULT_DATA_PATH
    with open(path, "r", encoding="utf-8") as f:
        raw_items = json.load(f)

    questions: List[Question] = []
    for item in raw_items:
        questions.append(
            Question(
                id=item["id"],
                category=item["category"],
                difficulty=item["difficulty"],
                question=item["question"],
                options=list(item["options"]),
                answer_index=int(item["answer_index"]),
                explanation=item["explanation"],
            )
        )
    return questions


def get_categories(questions: List[Question]) -> List[str]:
    """Mengembalikan daftar kategori unik yang terurut."""
    return sorted({q.category for q in questions})


def get_difficulties(questions: List[Question]) -> List[str]:
    """Mengembalikan daftar tingkat kesulitan sesuai urutan logis."""
    order = {"Mudah": 1, "Menengah": 2, "Sulit": 3}
    unique = {q.difficulty for q in questions}
    return sorted(unique, key=lambda d: order.get(d, 99))


def shuffle_question_options(question: Question, rng: Optional[random.Random] = None) -> Question:
    """Mengacak urutan opsi jawaban sambil memperbarui answer_index secara akurat."""
    generator = rng or random
    indexed_options = list(enumerate(question.options))
    generator.shuffle(indexed_options)

    new_options = [opt for _, opt in indexed_options]
    new_answer_index = next(
        idx for idx, (orig_idx, _) in enumerate(indexed_options) if orig_idx == question.answer_index
    )

    return Question(
        id=question.id,
        category=question.category,
        difficulty=question.difficulty,
        question=question.question,
        options=new_options,
        answer_index=new_answer_index,
        explanation=question.explanation,
    )


def build_quiz_set(
    questions: List[Question],
    category: str = "Semua Kategori",
    difficulty: str = "Semua Tingkat",
    num_questions: int = 10,
    shuffle_questions: bool = True,
    shuffle_options: bool = True,
    seed: Optional[int] = None,
) -> List[Question]:
    """Menyaring dan menyiapkan set soal sesuai konfigurasi pengguna."""
    rng = random.Random(seed) if seed is not None else random

    filtered = [
        q
        for q in questions
        if (category == "Semua Kategori" or q.category == category)
        and (difficulty == "Semua Tingkat" or q.difficulty == difficulty)
    ]

    if shuffle_questions:
        rng.shuffle(filtered)

    selected = filtered[: max(1, min(num_questions, len(filtered)))] if filtered else []

    if shuffle_options:
        selected = [shuffle_question_options(q, rng=rng) for q in selected]

    return selected

"""Model data untuk aplikasi kuis interaktif."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Question:
    """Merepresentasikan satu soal pilihan ganda."""

    id: str
    category: str
    difficulty: str
    question: str
    options: List[str]
    answer_index: int
    explanation: str

    @property
    def correct_answer(self) -> str:
        """Mengembalikan teks jawaban yang benar."""
        return self.options[self.answer_index]


@dataclass
class QuizConfig:
    """Konfigurasi sesi kuis yang dipilih pengguna."""

    player_name: str = "Peserta"
    category: str = "Semua Kategori"
    difficulty: str = "Semua Tingkat"
    num_questions: int = 10
    mode: str = "Latihan (Pembahasan Langsung)"
    shuffle_questions: bool = True
    shuffle_options: bool = True


@dataclass
class UserAnswer:
    """Mencatat jawaban pengguna untuk satu soal."""

    question_id: str
    selected_index: Optional[int]
    is_correct: bool
    points_earned: int = 0


@dataclass
class CategoryStat:
    """Statistik performa pengguna pada satu kategori."""

    category: str
    total: int = 0
    correct: int = 0

    @property
    def accuracy(self) -> float:
        """Mengembalikan persentase akurasi (0-100)."""
        return (self.correct / self.total * 100.0) if self.total > 0 else 0.0


@dataclass
class QuizResult:
    """Ringkasan hasil akhir satu sesi kuis."""

    player_name: str
    total_questions: int
    correct_count: int
    total_score: int
    max_possible_score: int
    best_streak: int
    accuracy: float
    grade_title: str
    grade_badge: str
    category_stats: Dict[str, CategoryStat] = field(default_factory=dict)

"""Entry point aplikasi Streamlit Kuis Interaktif Dasar-Dasar Teknologi Informasi."""

import streamlit as st

from src.models import UserAnswer
from src.question_bank import (
    build_quiz_set,
    get_categories,
    get_difficulties,
    load_questions,
)
from src.quiz_engine import calculate_points, compute_quiz_result
from src.styles import inject_custom_styles
from src.ui_components import (
    render_hero_banner,
    render_question_screen,
    render_result_screen,
    render_sidebar_config,
    render_welcome_screen,
)


def init_session_state() -> None:
    """Inisialisasi state sesi Streamlit."""
    defaults = {
        "quiz_status": "welcome",  # welcome | playing | finished
        "quiz_questions": [],
        "current_index": 0,
        "answers": {},
        "current_score": 0,
        "current_streak": 0,
        "best_streak": 0,
        "leaderboard": [],
        "result_recorded": False,
        "active_mode": "Latihan (Pembahasan Langsung)",
        "player_name": "Peserta",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_quiz() -> None:
    """Mengembalikan state kuis ke halaman awal."""
    st.session_state["quiz_status"] = "welcome"
    st.session_state["quiz_questions"] = []
    st.session_state["current_index"] = 0
    st.session_state["answers"] = {}
    st.session_state["current_score"] = 0
    st.session_state["current_streak"] = 0
    st.session_state["best_streak"] = 0
    st.session_state["result_recorded"] = False


def main() -> None:
    """Fungsi utama pengelola alur aplikasi."""
    st.set_page_config(
        page_title="Kuis Dasar Teknologi Informasi",
        page_icon="⚡",
        layout="centered",
        initial_sidebar_state="expanded",
    )
    inject_custom_styles()
    init_session_state()

    all_questions = load_questions()
    categories = get_categories(all_questions)
    difficulties = get_difficulties(all_questions)

    is_running = st.session_state["quiz_status"] == "playing"
    config = render_sidebar_config(
        categories=categories,
        difficulties=difficulties,
        total_available=len(all_questions),
        is_quiz_running=is_running,
    )
    st.session_state["player_name"] = config.player_name

    render_hero_banner()

    status = st.session_state["quiz_status"]

    if status == "welcome":
        filtered_preview = build_quiz_set(
            all_questions,
            category=config.category,
            difficulty=config.difficulty,
            num_questions=len(all_questions),
            shuffle_questions=False,
            shuffle_options=False,
        )

        def start_quiz() -> None:
            selected_questions = build_quiz_set(
                all_questions,
                category=config.category,
                difficulty=config.difficulty,
                num_questions=config.num_questions,
                shuffle_questions=config.shuffle_questions,
                shuffle_options=config.shuffle_options,
            )
            st.session_state["quiz_questions"] = selected_questions
            st.session_state["quiz_status"] = "playing"
            st.session_state["current_index"] = 0
            st.session_state["answers"] = {}
            st.session_state["current_score"] = 0
            st.session_state["current_streak"] = 0
            st.session_state["best_streak"] = 0
            st.session_state["result_recorded"] = False
            st.session_state["active_mode"] = config.mode

        render_welcome_screen(
            all_questions=all_questions,
            filtered_count=len(filtered_preview),
            config=config,
            on_start=start_quiz,
        )

    elif status == "playing":
        questions = st.session_state["quiz_questions"]
        idx = st.session_state["current_index"]
        current_q = questions[idx]
        existing_ans = st.session_state["answers"].get(current_q.id)

        def submit_answer(selected_idx: int) -> None:
            is_correct = selected_idx == current_q.answer_index
            if is_correct:
                st.session_state["current_streak"] += 1
                st.session_state["best_streak"] = max(
                    st.session_state["best_streak"],
                    st.session_state["current_streak"],
                )
            else:
                st.session_state["current_streak"] = 0

            pts = calculate_points(
                difficulty=current_q.difficulty,
                is_correct=is_correct,
                current_streak=st.session_state["current_streak"],
            )
            st.session_state["current_score"] += pts
            st.session_state["answers"][current_q.id] = UserAnswer(
                question_id=current_q.id,
                selected_index=selected_idx,
                is_correct=is_correct,
                points_earned=pts,
            )

        def go_next() -> None:
            if idx + 1 < len(questions):
                st.session_state["current_index"] += 1
            else:
                st.session_state["quiz_status"] = "finished"

        render_question_screen(
            question=current_q,
            current_idx=idx,
            total_questions=len(questions),
            current_score=st.session_state["current_score"],
            current_streak=st.session_state["current_streak"],
            mode=st.session_state["active_mode"],
            existing_answer=existing_ans,
            on_submit_answer=submit_answer,
            on_next=go_next,
            on_restart=reset_quiz,
        )

    elif status == "finished":
        questions = st.session_state["quiz_questions"]
        answers = st.session_state["answers"]
        result = compute_quiz_result(
            player_name=st.session_state["player_name"],
            questions=questions,
            answers=answers,
            best_streak=st.session_state["best_streak"],
        )

        if not st.session_state["result_recorded"]:
            st.session_state["leaderboard"].append(
                {
                    "Nama": result.player_name,
                    "Skor": result.total_score,
                    "Benar": f"{result.correct_count}/{result.total_questions}",
                    "Akurasi": f"{result.accuracy:.1f}%",
                    "Streak Terbaik": f"{result.best_streak}x",
                    "Predikat": f"{result.grade_badge} {result.grade_title}",
                }
            )
            st.session_state["leaderboard"] = sorted(
                st.session_state["leaderboard"],
                key=lambda row: row["Skor"],
                reverse=True,
            )
            st.session_state["result_recorded"] = True

        render_result_screen(
            result=result,
            questions=questions,
            answers=answers,
            leaderboard=st.session_state["leaderboard"],
            on_restart=reset_quiz,
        )


if __name__ == "__main__":
    main()

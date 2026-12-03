"""Komponen antarmuka pengguna modular untuk halaman pembuka, kuis, dan hasil."""

from typing import Callable, Dict, List

import streamlit as st

from src.models import Question, QuizConfig, QuizResult, UserAnswer


DIFFICULTY_BADGE_CLASS = {
    "Mudah": "badge-easy",
    "Menengah": "badge-medium",
    "Sulit": "badge-hard",
}

CATEGORY_DESCRIPTIONS = {
    "Perangkat Keras & Arsitektur": ("🖥️", "CPU, RAM vs SSD, cache, dan sistem biner."),
    "Sistem Operasi & Berkas": ("⚙️", "Kernel, manajemen proses, CLI vs GUI, dan deadlock."),
    "Jaringan Komputer & Internet": ("🌐", "DNS, HTTPS, IP privat, router, dan OSI Layer."),
    "Basis Data & Pemrograman": ("🗄️", "SQL, tipe data, Git, dan pertukaran data JSON."),
    "Keamanan Siber & Etika Digital": ("🛡️", "Phishing, MFA, CIA Triad, enkripsi vs hashing."),
}


def render_hero_banner() -> None:
    """Menampilkan spanduk utama aplikasi."""
    st.markdown(
        """
        <div class="hero-banner">
            <h1>⚡ Kuis Interaktif: Dasar-Dasar Teknologi Informasi</h1>
            <p>Uji pemahamanmu seputar arsitektur komputer, sistem operasi, jaringan, basis data, dan keamanan siber dengan umpan balik instan & analitik skor.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar_config(
    all_questions: List[Question],
    categories: List[str],
    difficulties: List[str],
    is_quiz_running: bool,
) -> QuizConfig:
    """Merender panel pengaturan kuis di sidebar dengan jumlah soal dinamis sesuai filter."""
    with st.sidebar:
        st.header("🎛️ Pengaturan Kuis")

        player_name = st.text_input(
            "Nama Peserta",
            value=st.session_state.get("player_name", "Peserta"),
            max_chars=30,
            disabled=is_quiz_running,
        )

        category = st.selectbox(
            "Kategori Materi",
            options=["Semua Kategori"] + categories,
            disabled=is_quiz_running,
        )

        difficulty = st.selectbox(
            "Tingkat Kesulitan",
            options=["Semua Tingkat"] + difficulties,
            disabled=is_quiz_running,
        )

        matching_count = sum(
            1
            for q in all_questions
            if (category == "Semua Kategori" or q.category == category)
            and (difficulty == "Semua Tingkat" or q.difficulty == difficulty)
        )

        if matching_count > 1:
            default_q = min(10, matching_count)
            num_questions = st.slider(
                f"Jumlah Soal (Tersedia: {matching_count})",
                min_value=1,
                max_value=matching_count,
                value=default_q,
                disabled=is_quiz_running,
            )
        elif matching_count == 1:
            st.info("Tersedia 1 soal yang cocok dengan filter.")
            num_questions = 1
        else:
            st.warning("Belum ada soal untuk filter ini.")
            num_questions = 1

        mode = st.radio(
            "Mode Kuis",
            options=[
                "Latihan (Pembahasan Langsung)",
                "Ujian (Pembahasan di Akhir)",
            ],
            disabled=is_quiz_running,
        )

        shuffle_questions = st.checkbox("Acak Urutan Soal", value=True, disabled=is_quiz_running)
        shuffle_options = st.checkbox("Acak Opsi Jawaban", value=True, disabled=is_quiz_running)

        st.divider()
        st.caption(
            "💡 **Sistem Poin:** Mudah (100), Menengah (150), Sulit (200) + **Streak Bonus** hingga +100 poin per jawaban benar beruntun!"
        )

    return QuizConfig(
        player_name=player_name,
        category=category,
        difficulty=difficulty,
        num_questions=num_questions,
        mode=mode,
        shuffle_questions=shuffle_questions,
        shuffle_options=shuffle_options,
    )


def render_welcome_screen(
    all_questions: List[Question],
    filtered_count: int,
    config: QuizConfig,
    on_start: Callable[[], None],
) -> None:
    """Menampilkan halaman pembuka sebelum kuis dimulai."""
    col1, col2, col3 = st.columns(3)
    col1.metric("📚 Total Bank Soal", f"{len(all_questions)} Soal")
    col2.metric("🎯 Soal Dipilih", f"{min(config.num_questions, filtered_count)} / {filtered_count} Tersedia")
    col3.metric("🧭 Mode Aktif", "Latihan" if "Latihan" in config.mode else "Ujian")

    st.subheader("Cakupan Materi Utama")
    cols = st.columns(2)
    for idx, (cat_name, (icon, desc)) in enumerate(CATEGORY_DESCRIPTIONS.items()):
        with cols[idx % 2]:
            st.markdown(
                f"""
                <div class="topic-card" style="margin-bottom: 0.75rem;">
                    <h4>{icon} {cat_name}</h4>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")
    if filtered_count == 0:
        st.warning("Tidak ada soal yang cocok dengan kombinasi kategori dan tingkat kesulitan tersebut. Silakan ubah filter di sidebar.")
    else:
        if st.button("🚀 Mulai Kuis Sekarang", type="primary", use_container_width=True):
            on_start()
            st.rerun()


def render_question_screen(
    question: Question,
    current_idx: int,
    total_questions: int,
    current_score: int,
    current_streak: int,
    mode: str,
    existing_answer: UserAnswer | None,
    on_submit_answer: Callable[[int], None],
    on_next: Callable[[], None],
    on_restart: Callable[[], None],
) -> None:
    """Menampilkan satu soal interaktif beserta progres dan umpan balik."""
    progress = (current_idx + 1) / total_questions

    hud1, hud2, hud3, hud4 = st.columns(4)
    hud1.metric("📌 Soal", f"{current_idx + 1} / {total_questions}")
    hud2.metric("⭐ Skor", f"{current_score}")
    hud3.metric("🔥 Streak", f"{current_streak}x")
    with hud4:
        st.write("")
        if st.button("🔄 Keluar / Reset", use_container_width=True):
            on_restart()
            st.rerun()

    st.progress(progress, text=f"Progres Kuis: {int(progress * 100)}%")

    diff_class = DIFFICULTY_BADGE_CLASS.get(question.difficulty, "badge-easy")
    st.markdown(
        f"""
        <div class="question-card">
            <div class="badge-row">
                <span class="badge badge-category">{question.category}</span>
                <span class="badge {diff_class}">Tingkat: {question.difficulty}</span>
            </div>
            <div class="question-text">{question.question}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    option_labels = [f"{chr(65 + i)}. {opt}" for i, opt in enumerate(question.options)]
    is_answered = existing_answer is not None

    default_index = existing_answer.selected_index if existing_answer is not None else 0
    selected_label = st.radio(
        "Pilih satu jawaban yang paling tepat:",
        options=option_labels,
        index=default_index,
        key=f"radio_{question.id}_{current_idx}",
        disabled=is_answered,
    )
    selected_idx = option_labels.index(selected_label)

    if not is_answered:
        if st.button("✅ Kunci Jawaban", type="primary", use_container_width=True):
            on_submit_answer(selected_idx)
            st.rerun()
    else:
        if "Latihan" in mode:
            if existing_answer.is_correct:
                st.success(f"🎉 Tepat sekali! (+{existing_answer.points_earned} poin)")
            else:
                st.error(
                    f"❌ Kurang tepat. Jawaban yang benar: **{chr(65 + question.answer_index)}. {question.correct_answer}**"
                )
            st.info(f"💡 **Pembahasan:** {question.explanation}")
        else:
            st.info("📝 Jawaban Anda telah disimpan. Pembahasan lengkap akan ditampilkan setelah kuis selesai.")

        is_last = current_idx + 1 >= total_questions
        next_label = "🏁 Lihat Hasil Akhir" if is_last else "➡️ Soal Berikutnya"
        if st.button(next_label, type="primary", use_container_width=True):
            on_next()
            st.rerun()


def render_result_screen(
    result: QuizResult,
    questions: List[Question],
    answers: Dict[str, UserAnswer],
    leaderboard: List[dict],
    on_restart: Callable[[], None],
) -> None:
    """Menampilkan ringkasan skor, grafik per kategori, leaderboard, dan pembahasan."""
    if result.accuracy >= 80:
        st.balloons()

    st.markdown(
        f"""
        <div class="result-banner">
            <div style="font-size: 2.6rem;">{result.grade_badge}</div>
            <h2>{result.grade_title}</h2>
            <p>Selamat menyelesaikan kuis, <strong>{result.player_name}</strong>! Akurasi kamu mencapai <strong>{result.accuracy:.1f}%</strong>.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("🏆 Skor Total", f"{result.total_score} pts")
    m2.metric("🎯 Jawaban Benar", f"{result.correct_count} / {result.total_questions}")
    m3.metric("📊 Akurasi", f"{result.accuracy:.1f}%")
    m4.metric("🔥 Streak Terbaik", f"{result.best_streak}x")

    st.subheader("📈 Performa per Kategori")
    chart_data = {
        stat.category: round(stat.accuracy, 1)
        for stat in result.category_stats.values()
    }
    st.bar_chart(chart_data, y_label="Akurasi (%)", color="#0ea5e9")

    with st.expander("🏅 Papan Skor Sesi Ini", expanded=False):
        st.dataframe(leaderboard, use_container_width=True, hide_index=True)

    st.subheader("📖 Tinjauan & Pembahasan Soal")
    filter_review = st.radio(
        "Filter tinjauan:",
        options=["Semua Soal", "Hanya Jawaban Salah"],
        horizontal=True,
    )

    shown_any = False
    for idx, q in enumerate(questions, start=1):
        ans = answers.get(q.id)
        is_correct = ans.is_correct if ans else False
        if filter_review == "Hanya Jawaban Salah" and is_correct:
            continue

        shown_any = True
        status_icon = "✅" if is_correct else "❌"
        with st.expander(f"{status_icon} Soal {idx}: {q.question[:80]}..."):
            st.markdown(f"**Kategori:** {q.category} | **Kesulitan:** {q.difficulty}")
            st.markdown(f"**Pertanyaan:** {q.question}")
            user_choice = (
                f"{chr(65 + ans.selected_index)}. {q.options[ans.selected_index]}"
                if ans and ans.selected_index is not None
                else "Tidak dijawab"
            )
            st.markdown(f"**Jawaban Anda:** {user_choice}")
            st.markdown(f"**Jawaban Benar:** {chr(65 + q.answer_index)}. {q.correct_answer}")
            st.info(f"💡 **Pembahasan:** {q.explanation}")

    if not shown_any:
        st.success("Sempurna! Tidak ada jawaban yang salah pada sesi ini.")

    st.write("")
    if st.button("🔁 Main Lagi dengan Pengaturan Baru", type="primary", use_container_width=True):
        on_restart()
        st.rerun()

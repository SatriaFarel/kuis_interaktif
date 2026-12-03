"""Kustomisasi tampilan CSS modern untuk aplikasi Kuis Interaktif Streamlit."""

import streamlit as st


CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Latar belakang halus dan tata letak kontainer */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 920px;
}

/* Kartu Header Utama */
.hero-banner {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #0ea5e9 100%);
    padding: 2rem 2.2rem;
    border-radius: 20px;
    color: #ffffff;
    margin-bottom: 1.5rem;
    box-shadow: 0 12px 30px rgba(14, 165, 233, 0.18);
    border: 1px solid rgba(255, 255, 255, 0.12);
}

.hero-banner h1 {
    margin: 0 0 0.45rem 0;
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #ffffff;
}

.hero-banner p {
    margin: 0;
    font-size: 1rem;
    color: #e0f2fe;
    line-height: 1.55;
}

/* Kartu Soal */
.question-card {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 18px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 6px 20px rgba(15, 23, 42, 0.08);
}

.question-text {
    font-size: 1.2rem;
    font-weight: 700;
    line-height: 1.55;
    margin-top: 0.75rem;
    margin-bottom: 0.25rem;
}

/* Badge Kategori & Kesulitan */
.badge-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
}

.badge {
    display: inline-block;
    padding: 0.28rem 0.75rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.02em;
}

.badge-category {
    background-color: rgba(14, 165, 233, 0.15);
    color: #0284c7;
    border: 1px solid rgba(14, 165, 233, 0.35);
}

.badge-easy {
    background-color: rgba(16, 185, 129, 0.15);
    color: #059669;
    border: 1px solid rgba(16, 185, 129, 0.35);
}

.badge-medium {
    background-color: rgba(245, 158, 11, 0.15);
    color: #d97706;
    border: 1px solid rgba(245, 158, 11, 0.35);
}

.badge-hard {
    background-color: rgba(239, 68, 68, 0.15);
    color: #dc2626;
    border: 1px solid rgba(239, 68, 68, 0.35);
}

/* Kartu Kategori di Halaman Awal */
.topic-card {
    background: rgba(148, 163, 184, 0.07);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 14px;
    padding: 1rem 1.15rem;
    height: 100%;
    transition: transform 0.15s ease;
}

.topic-card h4 {
    margin: 0 0 0.35rem 0;
    font-size: 0.98rem;
    font-weight: 700;
}

.topic-card p {
    margin: 0;
    font-size: 0.84rem;
    opacity: 0.85;
    line-height: 1.45;
}

/* Kartu Hasil Akhir */
.result-banner {
    background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #10b981 100%);
    color: #ffffff;
    padding: 1.8rem 2rem;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 1.5rem;
    box-shadow: 0 12px 28px rgba(16, 185, 129, 0.2);
}

.result-banner h2 {
    margin: 0.25rem 0;
    font-size: 1.75rem;
    font-weight: 800;
    color: #ffffff;
}

.result-banner p {
    margin: 0;
    color: #d1fae5;
    font-size: 1rem;
}

/* Mempertegas Radio Button Pilihan */
div[role="radiogroup"] > label {
    padding: 0.75rem 1rem;
    border-radius: 12px;
    border: 1px solid rgba(148, 163, 184, 0.28);
    margin-bottom: 0.5rem;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

div[role="radiogroup"] > label:hover {
    border-color: #0ea5e9;
    background-color: rgba(14, 165, 233, 0.06);
}
</style>
"""


def inject_custom_styles() -> None:
    """Menyuntikkan CSS kustom ke halaman Streamlit."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

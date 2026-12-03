# ⚡ Kuis Interaktif Dasar-Dasar Teknologi Informasi (Streamlit)

Aplikasi kuis pilihan ganda interaktif berbasis **Python** dan **Streamlit** yang dirancang secara modular untuk melatih pemahaman konsep dasar Teknologi Informasi.

## ✨ Fitur Utama
- **5 Kategori Materi TI** (25 soal terkurasi beserta pembahasan):
  1. Perangkat Keras & Arsitektur
  2. Sistem Operasi & Berkas
  3. Jaringan Komputer & Internet
  4. Basis Data & Pemrograman
  5. Keamanan Siber & Etika Digital
- **2 Mode Bermain:**
  - *Mode Latihan:* Umpan balik benar/salah & pembahasan langsung setelah mengunci jawaban.
  - *Mode Ujian:* Jawaban disimpan dan pembahasan lengkap ditampilkan di akhir sesi.
- **Sistem Poin & Streak Bonus:** Poin bertingkat sesuai kesulitan (Mudah/Menengah/Sulit) plus bonus beruntun (*streak*).
- **Analitik Hasil & Papan Skor Sesi:** Grafik akurasi per kategori, predikat kelulusan, filter tinjauan soal salah, dan papan skor lokal.

## 📁 Struktur Proyek Modular
```text
kuis_it_streamlit/
├── app.py                      # Entry point & orkestrasi session state Streamlit
├── requirements.txt            # Daftar dependensi Python
├── README.md                   # Dokumentasi proyek
├── data/
│   └── questions.json          # Bank soal pilgan (JSON)
├── src/
│   ├── __init__.py
│   ├── models.py               # Dataclasses (Question, QuizConfig, UserAnswer, QuizResult)
│   ├── question_bank.py        # Loader JSON, filter kategori/kesulitan, pengacakan soal & opsi
│   ├── quiz_engine.py          # Perhitungan poin, streak bonus, grade, & statistik kategori
│   ├── styles.py               # Custom CSS (kartu modern, badge kategori & kesulitan)
│   └── ui_components.py        # Komponen UI modular (banner, sidebar, soal, hasil)
└── tests/
    ├── __init__.py
    └── test_quiz_engine.py     # Unit test untuk modul logika & bank soal
```

## 🚀 Cara Menjalankan
1. **Buat dan aktifkan virtual environment (opsional tapi disarankan):**
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   ```
2. **Instal dependensi:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Jalankan aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```
4. **Jalankan unit test:**
   ```bash
   python -m unittest discover -s tests -v
   ```

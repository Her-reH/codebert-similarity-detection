# Aplikasi Deteksi Kemiripan Source Code Menggunakan CodeBERT dan Machine Learning

Aplikasi desktop untuk mendeteksi kemiripan *source code* Python pada tugas mahasiswa. Aplikasi menggabungkan *embedding* CodeBERT, fitur pasangan, dan Support Vector Machine (SVM) untuk mengklasifikasikan setiap pasangan *source code* ke dalam kategori **tidak mirip**, **mirip**, atau **sangat mirip**.

Proyek ini dikembangkan sebagai bagian dari skripsi:

> **Aplikasi Deteksi Kemiripan Source Code Menggunakan CodeBERT dan Machine Learning untuk Mendukung Integritas Akademik Mahasiswa Informatika**
> Valwa Giraldy, Universitas Bunda Mulia

## Fitur

| Peran | Fitur |
|---|---|
| Mahasiswa | Login, ganti *password*, pemulihan *password* lewat email, melihat tugas, mengumpulkan *source code* (`.py` dan `.ipynb`) |
| Admin | Mengelola status akun mahasiswa dan dosen, mengelola data mata kuliah |
| Dosen | Mengelola tugas, melihat pengumpulan, memulai deteksi kemiripan, melihat hasil dan detail perbandingan, mengunduh laporan |

## Cara kerja deteksi

1. *Preprocessing*: komentar dan spasi dihapus, nama *identifier* diseragamkan.
2. *Embedding*: setiap *source code* diubah menjadi vektor 768 dimensi menggunakan CodeBERT, lalu melalui *whitening*.
3. Fitur pasangan: *cosine similarity* digabung dengan sebelas fitur kesamaan token, baris, dan konstanta angka.
4. Klasifikasi: SVM (kernel RBF) menentukan kategori, lalu verifikasi struktur dapat menaikkan kategori.
5. Nilai kemiripan: persentase baris yang memiliki padanan pada *source code* pasangannya.

## Hasil pengujian

| Data | CodeBERT dan SVM | *String matching* |
|---|---|---|
| Data uji (633 pasangan), F1-*macro* | 0,9558 | 0,5935 |
| Data uji (633 pasangan), *accuracy* | 0,9542 | 0,6114 |
| Pengujian perubahan *source code* (42 pasangan salinan), terdeteksi | 39 | 17 |

Rincian lengkap ada di Bab 4 skripsi dan folder `reports/ml/`.

## Struktur folder

```
CodeBERT/
├── main.py                  # titik masuk aplikasi
├── UI/                      # tampilan PySide6 (mahasiswa, admin, dosen)
├── services/                # autentikasi, password, email, deteksi
├── database/                # koneksi, pembuatan tabel, data awal, repository
├── config/                  # pengaturan dari file .env
├── ml/                      # preprocessing, CodeBERT, fitur, SVM, evaluasi
├── string_matching/         # metode pembanding string matching
├── scripts/                 # pembangun dataset LLM dan folder uji
├── tests/                   # unit test (pytest)
├── data/
│   ├── dataset/             # dataset HuggingFace dan LLM
│   └── models/              # model SVM hasil pelatihan
├── uji, uji1 ... uji6/      # folder uji beserta labels.csv
└── reports/ml/              # laporan pelatihan dan hasil pengujian
```

## Instalasi

Dibutuhkan Python 3.10 atau lebih baru (dikembangkan dengan Python 3.14 di Windows).

```bash
git clone https://github.com/SnapCoder4/<nama-repo>.git
cd <nama-repo>
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

Model CodeBERT (`microsoft/codebert-base`) diunduh otomatis dari HuggingFace saat pertama kali dijalankan, jadi koneksi internet diperlukan sekali di awal.

### Konfigurasi email (opsional)

Fitur pemulihan *password* membutuhkan akun SMTP. Salin `.env.example` menjadi `.env`, lalu isi:

```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=465
SMTP_USERNAME=email_anda@gmail.com
SMTP_PASSWORD=app_password_gmail
SMTP_FROM_EMAIL=email_anda@gmail.com
```

Untuk Gmail, gunakan *App Password*, bukan *password* akun. File `.env` tidak boleh di-*commit*.

### Membuat database

```bash
python -m database.init_db
python -m database.seed_db
```

`seed_db` membuat akun contoh untuk admin, dosen, dan mahasiswa. *Password* awal ditampilkan di terminal dan wajib diganti saat login pertama.

### Menjalankan aplikasi

```bash
python main.py
```

## Pelatihan dan pengujian ulang

```bash
# melatih ulang model
python -m ml.train_svm --overwrite

# menguji model pada folder uji
python -m ml.evaluate_benchmark uji1

# menjalankan string matching pada folder uji
python string_matching/string_matching.py uji1

# membandingkan kedua metode pada data uji
python -m ml.evaluate_string_matching

# unit test
python -m pytest
```

## Dataset

- **HuggingFace**: [Python Plagiarism Code Dataset](https://huggingface.co/datasets/nop12/python_plagiarism_code_dataset), 1.411 pasangan setelah penyaringan.
- **LLM**: 252 *source code* tugas *machine learning* (42 topik) yang dihasilkan dengan ChatGPT, membentuk 1.879 pasangan. *Prompt* pembuatannya ada di Lampiran 1 skripsi.

## Keamanan

- *Password* disimpan sebagai *hash* PBKDF2-SHA256 (600.000 iterasi) dengan *salt* acak.
- Akun diblokir 24 jam setelah 5 kali gagal login.
- Token pemulihan *password* dibuat acak, disimpan dalam bentuk *hash*, berlaku terbatas, dan hanya bisa dipakai sekali.
- Seluruh *query* database memakai parameter, bukan penggabungan teks.
- Kredensial SMTP dibaca dari `.env` dan tidak disimpan di kode.

## Batasan

- Hanya untuk *source code* Python.
- Hasil deteksi adalah alat bantu pemeriksaan, bukan penentu akhir plagiarisme. Pasangan yang diberi catatan "periksa manual" perlu dicek langsung oleh dosen.
- Pada tugas dengan solusi yang sangat seragam (misalnya eksplorasi data pada dataset yang sama), aplikasi cenderung menghasilkan banyak salah alarm.

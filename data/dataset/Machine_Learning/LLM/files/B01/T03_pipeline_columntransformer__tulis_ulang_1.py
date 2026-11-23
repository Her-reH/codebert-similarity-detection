# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
ulang_1_14 = np.random.default_rng(31)
ulang_1_06 = 360
ulang_1_07 = pd.DataFrame({'study_hours': ulang_1_14.uniform(1, 9, ulang_1_06), 'attendance': ulang_1_14.uniform(50, 100, ulang_1_06), 'assignment': ulang_1_14.normal(70 + 0 * 2, 13, ulang_1_06), 'study_program': ulang_1_14.choice(['TI', 'SI', 'DKV'], ulang_1_06), 'scholarship': ulang_1_14.choice(['yes', 'no'], ulang_1_06)})
ulang_1_08 = 0.55 * ulang_1_07.study_hours + 0.035 * ulang_1_07.attendance + 0.025 * ulang_1_07.assignment
ulang_1_08 += ulang_1_07.study_program.map({'TI': 0.5, 'SI': -0.1, 'DKV': 0.2})
ulang_1_07['graduated'] = (ulang_1_08 + ulang_1_14.normal(0, 1.2, ulang_1_06) > 7.0).astype(int)
ulang_1_01 = ulang_1_07.drop(columns='graduated')
ulang_1_15 = ulang_1_07['graduated']
ulang_1_09 = ['study_hours', 'attendance', 'assignment']
ulang_1_04 = ['study_program', 'scholarship']
ulang_1_10 = Pipeline([('fill', SimpleImputer(strategy='median')), ('scale', StandardScaler())])
ulang_1_05 = Pipeline([('fill', SimpleImputer(strategy='most_frequent')), ('encode', OneHotEncoder(handle_unknown='ignore'))])
ulang_1_13 = ColumnTransformer([('numeric', ulang_1_10, ulang_1_09), ('category', ulang_1_05, ulang_1_04)])
ulang_1_03, ulang_1_02, ulang_1_17, ulang_1_16 = train_test_split(ulang_1_01, ulang_1_15, test_size=0.23, random_state=31, stratify=ulang_1_15)
ulang_1_11 = Pipeline([('prep', ulang_1_13), ('model', LogisticRegression(max_iter=800))])
ulang_1_11.fit(ulang_1_03, ulang_1_17)
ulang_1_12 = ulang_1_11.predict(ulang_1_02)
print('Alternatif: Skor uji pipeline:', round(accuracy_score(ulang_1_16, ulang_1_12), 4))
print('Alternatif: Jumlah kolom masukan:', ulang_1_01.shape[1])
print('Alternatif: Prediksi awal:', ulang_1_12[:10].tolist())
assert len(ulang_1_12) == len(ulang_1_16)
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
# ColumnTransformer memisahkan jalur berdasarkan tipe fitur.
# Pipeline mengurangi risiko preprocessing train dan test tidak konsisten.
# Pembagian data dilakukan sebelum pemanggilan fit.
# Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
# Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
# Penanganan kategori baru dibuat eksplisit pada encoder.
# Jumlah hasil prediksi diperiksa terhadap jumlah label uji.
# Pemilihan model dibuat sederhana agar alur pipeline mudah ditinjau.
# Nilai akurasi perlu dibaca bersama distribusi kelas.
# Pipeline mengikat preprocessing dan model dalam satu objek.
# Imputasi numerik menggunakan statistik yang dipelajari pada data latih.
# Kolom kategori diproses tanpa mengasumsikan urutan kategori.
# ColumnTransformer memisahkan jalur berdasarkan tipe fitur. Catatan 13.
# Pipeline mengurangi risiko preprocessing train dan test tidak konsisten. Catatan 14.
# Satu pipeline menyimpan urutan imputasi, scaling, encoding, dan pemodelan agar transformasi konsisten.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "tulis_ulang_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

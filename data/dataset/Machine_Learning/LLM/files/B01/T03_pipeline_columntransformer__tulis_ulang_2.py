# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def ulang_2_09():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_15 = np.random.default_rng(83)
    ulang_2_06 = 425
    ulang_2_07 = pd.DataFrame({'study_hours': ulang_2_15.uniform(1, 9, ulang_2_06), 'attendance': ulang_2_15.uniform(50, 100, ulang_2_06), 'assignment': ulang_2_15.normal(70 + 1 * 2, 13, ulang_2_06), 'study_program': ulang_2_15.choice(['TI', 'SI', 'DKV'], ulang_2_06), 'scholarship': ulang_2_15.choice(['yes', 'no'], ulang_2_06)})
    ulang_2_08 = 0.55 * ulang_2_07.study_hours + 0.035 * ulang_2_07.attendance + 0.025 * ulang_2_07.assignment
    ulang_2_08 += ulang_2_07.study_program.map({'TI': 0.5, 'SI': -0.1, 'DKV': 0.2})
    ulang_2_07['graduated'] = (ulang_2_08 + ulang_2_15.normal(0, 1.2, ulang_2_06) > 7.0).astype(int)
    ulang_2_01 = ulang_2_07.drop(columns='graduated')
    ulang_2_16 = ulang_2_07['graduated']
    ulang_2_10 = ['study_hours', 'attendance', 'assignment']
    ulang_2_04 = ['study_program', 'scholarship']
    ulang_2_11 = Pipeline([('fill', SimpleImputer(strategy='median')), ('scale', MinMaxScaler())])
    ulang_2_05 = Pipeline([('fill', SimpleImputer(strategy='most_frequent')), ('encode', OneHotEncoder(handle_unknown='ignore'))])
    ulang_2_14 = ColumnTransformer([('numeric', ulang_2_11, ulang_2_10), ('category', ulang_2_05, ulang_2_04)])
    ulang_2_03, ulang_2_02, ulang_2_18, ulang_2_17 = train_test_split(ulang_2_01, ulang_2_16, test_size=0.23, random_state=83, stratify=ulang_2_16)
    ulang_2_12 = Pipeline([('prep', ulang_2_14), ('model', RandomForestClassifier(n_estimators=90, max_depth=6, random_state=83))])
    ulang_2_12.fit(ulang_2_03, ulang_2_18)
    ulang_2_13 = ulang_2_12.predict(ulang_2_02)
    print('Alternatif: Skor uji pipeline:', round(accuracy_score(ulang_2_17, ulang_2_13), 4))
    print('Alternatif: Jumlah kolom masukan:', ulang_2_01.shape[1])
    print('Alternatif: Prediksi awal:', ulang_2_13[:10].tolist())
    assert len(ulang_2_13) == len(ulang_2_17)
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_09()
# Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
# Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
# Penanganan kategori baru dibuat eksplisit pada encoder.
# Jumlah hasil prediksi diperiksa terhadap jumlah label uji.
# Pemilihan model dibuat sederhana agar alur pipeline mudah ditinjau.
# Nilai akurasi perlu dibaca bersama distribusi kelas.
# Pipeline mengikat preprocessing dan model dalam satu objek.
# Imputasi numerik menggunakan statistik yang dipelajari pada data latih.
# Kolom kategori diproses tanpa mengasumsikan urutan kategori.
# Satu pipeline menyimpan urutan imputasi, scaling, encoding, dan pemodelan agar transformasi konsisten.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "tulis_ulang_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

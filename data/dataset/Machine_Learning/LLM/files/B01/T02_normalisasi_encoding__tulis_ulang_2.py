# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

def ulang_2_08():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_13 = np.random.default_rng(83)
    ulang_2_05 = 425
    ulang_2_06 = pd.DataFrame({'study_hours': ulang_2_13.uniform(1, 9, ulang_2_05), 'attendance': ulang_2_13.uniform(50, 100, ulang_2_05), 'assignment': ulang_2_13.normal(70 + 1 * 2, 13, ulang_2_05), 'study_program': ulang_2_13.choice(['TI', 'SI', 'DKV'], ulang_2_05), 'scholarship': ulang_2_13.choice(['yes', 'no'], ulang_2_05)})
    ulang_2_07 = 0.55 * ulang_2_06.study_hours + 0.035 * ulang_2_06.attendance + 0.025 * ulang_2_06.assignment
    ulang_2_07 += ulang_2_06.study_program.map({'TI': 0.5, 'SI': -0.1, 'DKV': 0.2})
    ulang_2_06['graduated'] = (ulang_2_07 + ulang_2_13.normal(0, 1.2, ulang_2_05) > 7.0).astype(int)
    ulang_2_01 = ulang_2_06.drop(columns='graduated')
    ulang_2_16 = ulang_2_06['graduated']
    ulang_2_10 = ['study_hours', 'attendance', 'assignment']
    ulang_2_04 = ['study_program', 'scholarship']
    ulang_2_12 = ColumnTransformer([('angka', MinMaxScaler(), ulang_2_10), ('kategori', OneHotEncoder(handle_unknown='ignore'), ulang_2_04)])
    ulang_2_03, ulang_2_02, ulang_2_18, ulang_2_17 = train_test_split(ulang_2_01, ulang_2_16, test_size=0.24, random_state=83, stratify=ulang_2_16)
    ulang_2_15 = ulang_2_12.fit_transform(ulang_2_03)
    ulang_2_14 = ulang_2_12.transform(ulang_2_02)
    print('Alternatif: Dimensi hasil encoding:', ulang_2_15.shape)
    ulang_2_09 = LogisticRegression(max_iter=1000)
    ulang_2_09.fit(ulang_2_15, ulang_2_18)
    ulang_2_11 = ulang_2_09.predict(ulang_2_14)
    print('Alternatif: Akurasi:', round(accuracy_score(ulang_2_17, ulang_2_11), 4))
    print('Alternatif: Contoh label prediksi:', ulang_2_11[:12].tolist())
    print('Alternatif: Jumlah kelas latih:', ulang_2_18.value_counts().to_dict())
    assert ulang_2_15.shape[0] == len(ulang_2_18)
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_08()
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.
# Kolom target tidak boleh ikut masuk ke proses scaling.
# Nilai numerik memiliki rentang yang berbeda sebelum normalisasi.
# Jumlah prediksi harus sama dengan jumlah baris pengujian.
# Fitur numerik dan kategorik diproses melalui jalur yang berbeda.
# Encoder menangani kategori yang muncul pada data latih.
# Scaler dipelajari hanya dari bagian data latih untuk menghindari kebocoran.
# Pembagian train dan test mempertahankan proporsi kelas.
# Preprocessing numerik dan kategorik dipelajari pada data latih lalu diterapkan pada data pengujian.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T02_normalisasi_encoding",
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

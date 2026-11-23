# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
ulang_1_12 = np.random.default_rng(31)
ulang_1_05 = 360
ulang_1_06 = pd.DataFrame({'study_hours': ulang_1_12.uniform(1, 9, ulang_1_05), 'attendance': ulang_1_12.uniform(50, 100, ulang_1_05), 'assignment': ulang_1_12.normal(70 + 0 * 2, 13, ulang_1_05), 'study_program': ulang_1_12.choice(['TI', 'SI', 'DKV'], ulang_1_05), 'scholarship': ulang_1_12.choice(['yes', 'no'], ulang_1_05)})
ulang_1_07 = 0.55 * ulang_1_06.study_hours + 0.035 * ulang_1_06.attendance + 0.025 * ulang_1_06.assignment
ulang_1_07 += ulang_1_06.study_program.map({'TI': 0.5, 'SI': -0.1, 'DKV': 0.2})
ulang_1_06['graduated'] = (ulang_1_07 + ulang_1_12.normal(0, 1.2, ulang_1_05) > 7.0).astype(int)
ulang_1_01 = ulang_1_06.drop(columns='graduated')
ulang_1_15 = ulang_1_06['graduated']
ulang_1_09 = ['study_hours', 'attendance', 'assignment']
ulang_1_04 = ['study_program', 'scholarship']
ulang_1_11 = ColumnTransformer([('angka', StandardScaler(), ulang_1_09), ('kategori', OneHotEncoder(handle_unknown='ignore'), ulang_1_04)])
ulang_1_03, ulang_1_02, ulang_1_17, ulang_1_16 = train_test_split(ulang_1_01, ulang_1_15, test_size=0.24, random_state=31, stratify=ulang_1_15)
ulang_1_14 = ulang_1_11.fit_transform(ulang_1_03)
ulang_1_13 = ulang_1_11.transform(ulang_1_02)
print('Alternatif: Dimensi hasil encoding:', ulang_1_14.shape)
ulang_1_08 = LogisticRegression(max_iter=900)
ulang_1_08.fit(ulang_1_14, ulang_1_17)
ulang_1_10 = ulang_1_08.predict(ulang_1_13)
print('Alternatif: Akurasi:', round(accuracy_score(ulang_1_16, ulang_1_10), 4))
print('Alternatif: Contoh label prediksi:', ulang_1_10[:12].tolist())
print('Alternatif: Jumlah kelas latih:', ulang_1_17.value_counts().to_dict())
assert ulang_1_14.shape[0] == len(ulang_1_17)
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
# Pembagian train dan test mempertahankan proporsi kelas.
# Bentuk matriks setelah encoding dapat lebih lebar dari data awal.
# Model sederhana digunakan untuk memeriksa kesiapan fitur.
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.
# Kolom target tidak boleh ikut masuk ke proses scaling.
# Nilai numerik memiliki rentang yang berbeda sebelum normalisasi.
# Jumlah prediksi harus sama dengan jumlah baris pengujian.
# Fitur numerik dan kategorik diproses melalui jalur yang berbeda.
# Encoder menangani kategori yang muncul pada data latih.
# Scaler dipelajari hanya dari bagian data latih untuk menghindari kebocoran.
# Pembagian train dan test mempertahankan proporsi kelas. Catatan 13.
# Bentuk matriks setelah encoding dapat lebih lebar dari data awal. Catatan 14.
# Model sederhana digunakan untuk memeriksa kesiapan fitur. Catatan 15.
# Preprocessing numerik dan kategorik dipelajari pada data latih lalu diterapkan pada data pengujian.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T02_normalisasi_encoding",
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

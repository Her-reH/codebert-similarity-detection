# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
ulang_1_01, ulang_1_12 = make_classification(n_samples=360, n_features=14, n_informative=5, n_redundant=3, random_state=31)
ulang_1_03, ulang_1_02, ulang_1_14, ulang_1_13 = train_test_split(ulang_1_01, ulang_1_12, test_size=0.25, random_state=31, stratify=ulang_1_12)
ulang_1_04 = LogisticRegression(max_iter=1000)
ulang_1_04.fit(ulang_1_03, ulang_1_14)
ulang_1_07 = accuracy_score(ulang_1_13, ulang_1_04.predict(ulang_1_02))
ulang_1_08 = SelectKBest(score_func=f_classif, k=6)
ulang_1_11 = ulang_1_08.fit_transform(ulang_1_03, ulang_1_14)
ulang_1_10 = ulang_1_08.transform(ulang_1_02)
ulang_1_05 = ulang_1_08.get_support(indices=True)
ulang_1_06 = LogisticRegression(max_iter=1000).fit(ulang_1_11, ulang_1_14)
ulang_1_09 = accuracy_score(ulang_1_13, ulang_1_06.predict(ulang_1_10))
print('Alternatif: Akurasi semua fitur:', round(ulang_1_07, 4))
print('Alternatif: Indeks terpilih:', ulang_1_05.tolist())
print('Alternatif: Akurasi fitur pilihan:', round(ulang_1_09, 4))
print('Alternatif: Ukuran matriks:', ulang_1_03.shape, 'Alternatif: ->', ulang_1_11.shape)
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
# Matriks uji ditransformasikan memakai selector yang sama.
# Jumlah fitur yang berkurang dapat menekan kompleksitas model.
# Skor uji dibandingkan pada pemisahan data yang sama.
# Metode seleksi yang berbeda memiliki asumsi yang berbeda pula.
# Fitur informatif sintetis ditentukan saat data dibuat.
# Fitur redundan dapat menambah dimensi tanpa banyak informasi baru.
# Pemilihan fitur tidak boleh menggunakan label dari data uji.
# Akurasi saja belum menggambarkan seluruh perilaku klasifikasi.
# Indeks fitur merupakan posisi kolom pada matriks awal.
# Baseline memakai seluruh fitur sebelum seleksi dijalankan.
# Skor seleksi dihitung hanya dengan bagian pelatihan.
# Indeks fitur terpilih ditampilkan agar hasil seleksi transparan.
# Matriks uji ditransformasikan memakai selector yang sama. Catatan 13.
# Jumlah fitur yang berkurang dapat menekan kompleksitas model. Catatan 14.
# Skor uji dibandingkan pada pemisahan data yang sama. Catatan 15.
# Metode seleksi yang berbeda memiliki asumsi yang berbeda pula. Catatan 16.
# Fitur informatif sintetis ditentukan saat data dibuat. Catatan 17.
# Fitur redundan dapat menambah dimensi tanpa banyak informasi baru. Catatan 18.
# Pemilihan fitur tidak boleh menggunakan label dari data uji. Catatan 19.
# Akurasi saja belum menggambarkan seluruh perilaku klasifikasi. Catatan 20.
# Indeks fitur merupakan posisi kolom pada matriks awal. Catatan 21.
# Baseline memakai seluruh fitur sebelum seleksi dijalankan. Catatan 22.
# Skor seleksi dihitung hanya dengan bagian pelatihan. Catatan 23.
# Selector dilatih dengan label training saja dan indeks fitur terpilih ditampilkan untuk audit.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T05_seleksi_fitur",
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

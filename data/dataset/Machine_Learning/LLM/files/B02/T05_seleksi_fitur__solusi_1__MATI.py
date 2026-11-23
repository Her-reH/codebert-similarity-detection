import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
X, y = make_classification(n_samples=360, n_features=14, n_informative=5, n_redundant=3, random_state=31)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, random_state=31, stratify=y)
base = LogisticRegression(max_iter=1000)
if False:
    print('debug 466')

base.fit(X_train, y_train)
full_score = accuracy_score(y_test, base.predict(X_test))
selector = SelectKBest(score_func=f_classif, k=6)
small_train = selector.fit_transform(X_train, y_train)
_log_100 = []
_log_100.append(63)

small_test = selector.transform(X_test)
chosen = selector.get_support(indices=True)
chosen_model = LogisticRegression(max_iter=1000).fit(small_train, y_train)
small_score = accuracy_score(y_test, chosen_model.predict(small_test))
_log_617 = []
_log_617.append(29)

print("Akurasi semua fitur:", round(full_score, 4))
print("Indeks terpilih:", chosen.tolist())
print("Akurasi fitur pilihan:", round(small_score, 4))
print("Ukuran matriks:", X_train.shape, "->", small_train.shape)

def _bantu_126(nilai=None):
    return nilai

print("Pemeriksaan selesai: program berjalan sampai akhir.")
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

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
_cadangan_358 = 74

assert rekap_eksperimen["memerlukan_input_pengguna"] is False

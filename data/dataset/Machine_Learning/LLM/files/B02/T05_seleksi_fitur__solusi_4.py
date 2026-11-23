import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import SelectKBest, chi2
from sklearn.preprocessing import MinMaxScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
def laporan(judul):
    print("=" * 42)
    print(judul)
    print("=" * 42)


def eksperimen():
    laporan("Praktikum Machine Learning")
    X, y = make_classification(n_samples=390, n_features=11, n_informative=4, n_redundant=2, random_state=211)
    X = MinMaxScaler().fit_transform(X)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, random_state=211, stratify=y)
    knn = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)
    score_full = accuracy_score(y_test, knn.predict(X_test))
    chooser = SelectKBest(chi2, k=4).fit(X_train, y_train)
    reduced_train, reduced_test = chooser.transform(X_train), chooser.transform(X_test)
    knn_reduced = KNeighborsClassifier(n_neighbors=5).fit(reduced_train, y_train)
    print("Skor chi-square:", np.round(chooser.scores_, 2).tolist())
    print("Fitur hasil seleksi:", np.flatnonzero(chooser.get_support()).tolist())
    print("Akurasi full/reduced:", round(score_full, 4), round(accuracy_score(y_test, knn_reduced.predict(reduced_test)), 4))
    return True


berhasil = eksperimen()
if berhasil:
    print("Semua tahap utama telah dieksekusi.")
# Baseline memakai seluruh fitur sebelum seleksi dijalankan.
# Skor seleksi dihitung hanya dengan bagian pelatihan.
# Indeks fitur terpilih ditampilkan agar hasil seleksi transparan.
# Matriks uji ditransformasikan memakai selector yang sama.
# Jumlah fitur yang berkurang dapat menekan kompleksitas model.
# Skor uji dibandingkan pada pemisahan data yang sama.
# Metode seleksi yang berbeda memiliki asumsi yang berbeda pula.
# Fitur informatif sintetis ditentukan saat data dibuat.
# Fitur redundan dapat menambah dimensi tanpa banyak informasi baru.
# Pemilihan fitur tidak boleh menggunakan label dari data uji.
# Akurasi saja belum menggambarkan seluruh perilaku klasifikasi.
# Indeks fitur merupakan posisi kolom pada matriks awal.
# Baseline memakai seluruh fitur sebelum seleksi dijalankan. Catatan 13.
# Skor seleksi dihitung hanya dengan bagian pelatihan. Catatan 14.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_4.py",
    "seed_asal": 211,
    "jumlah_observasi_rancangan": 390,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

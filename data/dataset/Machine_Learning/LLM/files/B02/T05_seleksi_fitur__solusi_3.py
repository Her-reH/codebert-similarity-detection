import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import RFE
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
class Praktikum:
    def __init__(self):
        self.status = "belum dijalankan"

    def run(self):
        X, y = make_classification(n_samples=510, n_features=12, n_informative=5, n_redundant=2, random_state=127)
        a, b, ya, yb = train_test_split(X, y, test_size=.27, random_state=127, stratify=y)
        selector = RFE(LinearSVC(dual="auto", random_state=127), n_features_to_select=5)
        xa = selector.fit_transform(a, ya)
        xb = selector.transform(b)
        all_model = LogisticRegression(max_iter=900).fit(a, ya)
        small_model = LogisticRegression(max_iter=900).fit(xa, ya)
        print("Ranking RFE:", selector.ranking_.tolist())
        print("Fitur aktif:", np.flatnonzero(selector.support_).tolist())
        print("Skor penuh:", round(accuracy_score(yb, all_model.predict(b)), 4))
        print("Skor terpilih:", round(accuracy_score(yb, small_model.predict(xb)), 4))
        self.status = "selesai"
        print("Status praktikum:", self.status)


if __name__ == "__main__":
    Praktikum().run()
# Pemilihan fitur tidak boleh menggunakan label dari data uji.
# Akurasi saja belum menggambarkan seluruh perilaku klasifikasi.
# Indeks fitur merupakan posisi kolom pada matriks awal.
# Baseline memakai seluruh fitur sebelum seleksi dijalankan.
# Skor seleksi dihitung hanya dengan bagian pelatihan.
# Indeks fitur terpilih ditampilkan agar hasil seleksi transparan.
# Matriks uji ditransformasikan memakai selector yang sama.
# Jumlah fitur yang berkurang dapat menekan kompleksitas model.
# Skor uji dibandingkan pada pemisahan data yang sama.
# Metode seleksi yang berbeda memiliki asumsi yang berbeda pula.
# Fitur informatif sintetis ditentukan saat data dibuat.
# Fitur redundan dapat menambah dimensi tanpa banyak informasi baru.
# Pemilihan fitur tidak boleh menggunakan label dari data uji. Catatan 13.
# Akurasi saja belum menggambarkan seluruh perilaku klasifikasi. Catatan 14.
# Indeks fitur merupakan posisi kolom pada matriks awal. Catatan 15.
# Baseline memakai seluruh fitur sebelum seleksi dijalankan. Catatan 16.
# Skor seleksi dihitung hanya dengan bagian pelatihan. Catatan 17.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_3.py",
    "seed_asal": 127,
    "jumlah_observasi_rancangan": 510,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

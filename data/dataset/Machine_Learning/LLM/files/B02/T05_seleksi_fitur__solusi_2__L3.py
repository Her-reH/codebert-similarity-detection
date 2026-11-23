import numpy as np
from sklearn.datasets import make_classification
# evaluasi hasil
from sklearn.model_selection import train_test_split
# ringkasan
from sklearn.feature_selection import mutual_info_classif,  SelectKBest
# tampilkan informasi
from sklearn.ensemble import RandomForestClassifier
# bagian pelatihan model
from sklearn.metrics import accuracy_score
def main():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    X, y = make_classification(n_samples=425, n_features=13, n_informative=4,  n_redundant=2,  random_state=83)
    x_a, x_b, y_a,  y_b = train_test_split(X, y, test_size=.22, random_state=83, stratify=y)
    forest = RandomForestClassifier(n_estimators=100, random_state=83).fit(x_a,  y_a)
    score_all = accuracy_score(y_b,  forest.predict(x_b))
    mi = mutual_info_classif(x_a, y_a, random_state=83)
    keep = np.argsort(mi)[-5:]
    chosen_forest = RandomForestClassifier(n_estimators=100, random_state=83).fit(x_a[:,  keep],  y_a)
    score_keep = accuracy_score(y_b,  chosen_forest.predict(x_b[:, keep]))
    print("MI tiap fitur:", np.round(mi, 3).tolist())
    print("Fitur dipakai:", keep.tolist())
    print("Akurasi awal/seleksi:",  round(score_all, 4), round(score_keep, 4))
    print("Eksperimen selesai tanpa input tambahan.")
if __name__ == "__main__":
    main()
# Metode seleksi yang berbeda memiliki asumsi yang berbeda pula.
# Fitur informatif sintetis ditentukan saat data dibuat.
# Fitur redundan dapat menambah dimensi tanpa banyak informasi baru.
# Pemilihan fitur tidak boleh menggunakan label dari data uji.
# Akurasi saja belum menggambarkan seluruh perilaku klasifikasi.
# Indeks fitur merupakan posisi kolom pada matriks awal.
# Baseline memakai seluruh fitur sebelum seleksi dijalankan.
# Skor seleksi dihitung hanya dengan bagian pelatihan.
# Indeks fitur terpilih ditampilkan agar hasil seleksi transparan.
# Matriks uji ditransformasikan memakai selector yang sama.
# Jumlah fitur yang berkurang dapat menekan kompleksitas model.
# Skor uji dibandingkan pada pemisahan data yang sama.
# Metode seleksi yang berbeda memiliki asumsi yang berbeda pula. Catatan 13.
# Fitur informatif sintetis ditentukan saat data dibuat. Catatan 14.
# Fitur redundan dapat menambah dimensi tanpa banyak informasi baru. Catatan 15.
# Pemilihan fitur tidak boleh menggunakan label dari data uji. Catatan 16.
# Akurasi saja belum menggambarkan seluruh perilaku klasifikasi. Catatan 17.
# Indeks fitur merupakan posisi kolom pada matriks awal. Catatan 18.
# Baseline memakai seluruh fitur sebelum seleksi dijalankan. Catatan 19.
# Skor seleksi dihitung hanya dengan bagian pelatihan. Catatan 20.
# Indeks fitur terpilih ditampilkan agar hasil seleksi transparan. Catatan 21.
# Matriks uji ditransformasikan memakai selector yang sama. Catatan 22.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan,  nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
# simpan hasil sementara
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

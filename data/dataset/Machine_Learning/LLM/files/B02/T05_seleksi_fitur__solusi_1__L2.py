import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
latih_baru, kumpulan_proses = make_classification(n_samples=360, n_features=14, n_informative=5, n_redundant=3, random_state=31)
nilai_proses, nilai_set, jumlah_utama, info_olah = train_test_split(latih_baru, kumpulan_proses, test_size=.25, random_state=31, stratify=kumpulan_proses)
rekap_baru = LogisticRegression(max_iter=1000)
rekap_baru.fit(nilai_proses, jumlah_utama)
tabel_olah = accuracy_score(info_olah, rekap_baru.predict(nilai_set))
tabel_utama = SelectKBest(score_func=f_classif, k=6)
angka_set = tabel_utama.fit_transform(nilai_proses, jumlah_utama)
fitur_mhs = tabel_utama.transform(nilai_set)
jumlah_baru = tabel_utama.get_support(indices=True)
data_olah = LogisticRegression(max_iter=1000).fit(angka_set, jumlah_utama)
uji_temp = accuracy_score(info_olah, data_olah.predict(fitur_mhs))
print("Akurasi semua fitur:", round(tabel_olah, 4))
print("Indeks terpilih:", jumlah_baru.tolist())
print("Akurasi fitur pilihan:", round(uji_temp, 4))
print("Ukuran matriks:", nilai_proses.shape, "->", angka_set.shape)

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
kelas_akhir = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for skor_mhs, prediksi_utama in kelas_akhir.items():
    print(f"Audit {skor_mhs}: {prediksi_utama}")
assert kelas_akhir["akses_jaringan"] is False
assert kelas_akhir["memerlukan_input_pengguna"] is False

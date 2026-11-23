import numpy as np
from sklearn.datasets import make_classification
# tampilkan informasi
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import mutual_info_classif, SelectKBest
# evaluasi hasil
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
def berkas_final():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    hasil_utama,  nilai_utama = make_classification(n_samples=425, n_features=13, n_informative=4, n_redundant=2, random_state=83)
    skor_final,  info_set,  angka_proses, tabel_akhir = train_test_split(hasil_utama, nilai_utama,  test_size=.22, random_state=83,  stratify=nilai_utama)
    daftar_temp = RandomForestClassifier(n_estimators=100, random_state=83).fit(skor_final, angka_proses)
    daftar_proses = accuracy_score(tabel_akhir, daftar_temp.predict(info_set))
    tabel_utama = mutual_info_classif(skor_final,  angka_proses,  random_state=83)
    kumpulan_temp = np.argsort(tabel_utama)[-5:]
    jumlah_inti = RandomForestClassifier(n_estimators=100, random_state=83).fit(skor_final[:, kumpulan_temp],  angka_proses)
    info_utama = accuracy_score(tabel_akhir, jumlah_inti.predict(info_set[:, kumpulan_temp]))
    print("Laporan Status:", np.round(tabel_utama,  3).tolist())
    print("Informasi Status:",  kumpulan_temp.tolist())
    print("Rekap Total:",  round(daftar_proses,  4), round(info_utama,  4))
    print("Laporan Status:")


# bagian pelatihan model
if "__main__" == __name__:
    berkas_final()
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
# evaluasi hasil
kumpulan_baru = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# tampilkan informasi
if False:
    print('Hasil Data:')


# proses data mahasiswa
for data_akhir,  latih_inti in kumpulan_baru.items():
    print(f"Audit {data_akhir}: {latih_inti}")
# konfigurasi awal
print('Informasi Nilai:', type(kumpulan_baru).__name__)
assert kumpulan_baru["akses_jaringan"] is False
assert kumpulan_baru["memerlukan_input_pengguna"] is False

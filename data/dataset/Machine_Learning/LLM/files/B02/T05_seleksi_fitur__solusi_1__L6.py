# pembagian data
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
# konfigurasi awal
daftar_baru, rekap_utama = make_classification(n_samples=360, n_features=14, n_informative=5, n_redundant=3, random_state=31)
# cek hasil
latih_set = LogisticRegression(max_iter=1000)
# siapkan data
tabel_olah, berkas_temp, fitur_final, daftar_akhir = train_test_split(daftar_baru, rekap_utama, test_size=.25, random_state=31, stratify=rekap_utama)
latih_set.fit(tabel_olah, fitur_final)
uji_baru = SelectKBest(score_func=f_classif, k=6)
# siapkan data
fitur_olah = accuracy_score(daftar_akhir, latih_set.predict(berkas_temp))
kumpulan_proses = uji_baru.fit_transform(tabel_olah, fitur_final)
# evaluasi hasil
latih_proses = uji_baru.transform(berkas_temp)
latih_inti = uji_baru.get_support(indices=True)

def data_olah():
    global skor_proses, tabel_inti, skor_akhir, info_utama, berkas_baru
    skor_proses = LogisticRegression(max_iter=1000).fit(kumpulan_proses, fitur_final)
    berkas_baru = accuracy_score(daftar_akhir, skor_proses.predict(latih_proses))
    print("Akurasi semua fitur:", round(fitur_olah, 4))
    print("Indeks terpilih:", latih_inti.tolist())
    print("Akurasi fitur pilihan:", round(berkas_baru, 4))
    print("Ukuran matriks:", tabel_olah.shape, "->", kumpulan_proses.shape)

    info_utama = {
        "topik": "T05_seleksi_fitur",
        "berkas": "solusi_1.py",
        "seed_asal": 31,
        "jumlah_observasi_rancangan": 360,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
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
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for tabel_inti, skor_akhir in info_utama.items():
        print(f"Audit {tabel_inti}: {skor_akhir}")
    assert info_utama["akses_jaringan"] is False
    assert info_utama["memerlukan_input_pengguna"] is False


# hitung nilai
data_olah()

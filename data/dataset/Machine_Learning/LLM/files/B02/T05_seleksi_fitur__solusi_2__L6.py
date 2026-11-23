# pembagian data
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import mutual_info_classif, SelectKBest
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
# konfigurasi awal
def daftar_baru():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    angka_temp, data_olah = make_classification(n_samples=425, n_features=13, n_informative=4, n_redundant=2, random_state=83)
    fitur_olah, tabel_inti, skor_akhir, angka_proses = train_test_split(angka_temp, data_olah, test_size=.22, random_state=83, stratify=data_olah)
    tabel_temp = RandomForestClassifier(n_estimators=100, random_state=83).fit(fitur_olah, skor_akhir)
    latih_inti = accuracy_score(angka_proses, tabel_temp.predict(tabel_inti))
    berkas_temp = mutual_info_classif(fitur_olah, skor_akhir, random_state=83)
    jumlah_inti = np.argsort(berkas_temp)[-5:]
    kumpulan_mhs = RandomForestClassifier(n_estimators=100, random_state=83).fit(fitur_olah[:, jumlah_inti], skor_akhir)
    skor_proses = accuracy_score(angka_proses, kumpulan_mhs.predict(tabel_inti[:, jumlah_inti]))
    print("MI tiap fitur:", np.round(berkas_temp, 3).tolist())
    print("Fitur dipakai:", jumlah_inti.tolist())
    print("Akurasi awal/seleksi:", round(latih_inti, 4), round(skor_proses, 4))
    print("Eksperimen selesai tanpa input tambahan.")


# cek hasil
if "__main__" == __name__:
    daftar_baru()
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
# siapkan data
def jumlah_proses():
    global uji_olah, tabel_olah, latih_set
    latih_set = {
        "topik": "T05_seleksi_fitur",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for uji_olah, tabel_olah in latih_set.items():
        print(f"Audit {uji_olah}: {tabel_olah}")
    assert latih_set["akses_jaringan"] is False
    assert latih_set["memerlukan_input_pengguna"] is False


jumlah_proses()

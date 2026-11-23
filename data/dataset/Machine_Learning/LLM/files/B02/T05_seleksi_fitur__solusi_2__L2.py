import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import mutual_info_classif, SelectKBest
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
def data_olah():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    latih_baru, angka_set = make_classification(n_samples=425, n_features=13, n_informative=4, n_redundant=2, random_state=83)
    uji_temp, fitur_mhs, kumpulan_proses, info_olah = train_test_split(latih_baru, angka_set, test_size=.22, random_state=83, stratify=angka_set)
    nilai_proses = RandomForestClassifier(n_estimators=100, random_state=83).fit(uji_temp, kumpulan_proses)
    kelas_akhir = accuracy_score(info_olah, nilai_proses.predict(fitur_mhs))
    tabel_olah = mutual_info_classif(uji_temp, kumpulan_proses, random_state=83)
    rekap_baru = np.argsort(tabel_olah)[-5:]
    nilai_set = RandomForestClassifier(n_estimators=100, random_state=83).fit(uji_temp[:, rekap_baru], kumpulan_proses)
    tabel_utama = accuracy_score(info_olah, nilai_set.predict(fitur_mhs[:, rekap_baru]))
    print("MI tiap fitur:", np.round(tabel_olah, 3).tolist())
    print("Fitur dipakai:", rekap_baru.tolist())
    print("Akurasi awal/seleksi:", round(kelas_akhir, 4), round(tabel_utama, 4))
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    data_olah()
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
prediksi_utama = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for jumlah_baru, skor_mhs in prediksi_utama.items():
    print(f"Audit {jumlah_baru}: {skor_mhs}")
assert prediksi_utama["akses_jaringan"] is False
assert prediksi_utama["memerlukan_input_pengguna"] is False

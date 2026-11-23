# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import mutual_info_classif, SelectKBest
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def ulang_2_05():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_01, ulang_2_11 = make_classification(n_samples=425, n_features=13, n_informative=4, n_redundant=2, random_state=83)
    ulang_2_09, ulang_2_10, ulang_2_12, ulang_2_13 = train_test_split(ulang_2_01, ulang_2_11, test_size=0.22, random_state=83, stratify=ulang_2_11)
    ulang_2_03 = RandomForestClassifier(n_estimators=100, random_state=83).fit(ulang_2_09, ulang_2_12)
    ulang_2_07 = accuracy_score(ulang_2_13, ulang_2_03.predict(ulang_2_10))
    ulang_2_06 = mutual_info_classif(ulang_2_09, ulang_2_12, random_state=83)
    ulang_2_04 = np.argsort(ulang_2_06)[-5:]
    ulang_2_02 = RandomForestClassifier(n_estimators=100, random_state=83).fit(ulang_2_09[:, ulang_2_04], ulang_2_12)
    ulang_2_08 = accuracy_score(ulang_2_13, ulang_2_02.predict(ulang_2_10[:, ulang_2_04]))
    print('Alternatif: MI tiap fitur:', np.round(ulang_2_06, 3).tolist())
    print('Alternatif: Fitur dipakai:', ulang_2_04.tolist())
    print('Alternatif: Akurasi awal/seleksi:', round(ulang_2_07, 4), round(ulang_2_08, 4))
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_05()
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
# Selector dilatih dengan label training saja dan indeks fitur terpilih ditampilkan untuk audit.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T05_seleksi_fitur",
    "berkas": "tulis_ulang_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

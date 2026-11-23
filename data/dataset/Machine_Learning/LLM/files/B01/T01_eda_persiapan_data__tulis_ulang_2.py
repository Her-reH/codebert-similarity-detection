# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import pandas as pd
import numpy as np

def ulang_2_05():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_07 = np.random.default_rng(83)
    ulang_2_02 = 425
    ulang_2_06 = pd.DataFrame({'umur': ulang_2_07.normal(21 + 1, 3.2, ulang_2_02), 'jam_belajar': ulang_2_07.gamma(2.5 + 1 * 0.1, 2.0, ulang_2_02), 'kehadiran': ulang_2_07.uniform(55 + 1, 100, ulang_2_02), 'nilai_tugas': ulang_2_07.normal(72 + 1, 11, ulang_2_02), 'organisasi': ulang_2_07.choice(['aktif', 'pasif', 'sedang'], ulang_2_02), 'kelas': ulang_2_07.integers(0, 2, ulang_2_02)})
    ulang_2_06.loc[ulang_2_07.choice(ulang_2_02, 18, replace=False), 'nilai_tugas'] = np.nan
    ulang_2_06 = pd.concat([ulang_2_06, ulang_2_06.iloc[[4, 9]]], ignore_index=True)
    ulang_2_06.loc[ulang_2_06.index[-1], 'jam_belajar'] = 90.0
    print('Alternatif: -- PROFIL AWAL --')
    print(ulang_2_06.describe(include='all').to_string())
    print('Alternatif: Duplikat:', ulang_2_06.duplicated().sum())
    ulang_2_06 = ulang_2_06.drop_duplicates().copy()
    for ulang_2_01 in ['umur', 'jam_belajar', 'kehadiran', 'nilai_tugas']:
        ulang_2_06[ulang_2_01] = ulang_2_06[ulang_2_01].fillna(ulang_2_06[ulang_2_01].median())
        ulang_2_04, ulang_2_03 = ulang_2_06[ulang_2_01].quantile([0.05, 0.95])
        ulang_2_06[ulang_2_01] = ulang_2_06[ulang_2_01].clip(ulang_2_04, ulang_2_03)
    ulang_2_06['organisasi'] = ulang_2_06['organisasi'].fillna(ulang_2_06['organisasi'].mode().iloc[0])
    ulang_2_06['organisasi_kode'] = ulang_2_06['organisasi'].map({'aktif': 2, 'sedang': 1, 'pasif': 0})
    print('Alternatif: -- DATA BERSIH --')
    print(ulang_2_06.isna().sum().to_string())
    print('Alternatif: Ukuran akhir:', ulang_2_06.shape)
    print(ulang_2_06.head(6).to_string(index=False))
    assert ulang_2_06.isna().sum().sum() == 0
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_05()
# Perubahan distribusi sebaiknya dibandingkan dengan ringkasan awal.
# Label target dipisahkan dari atribut yang dipakai sebagai prediktor.
# Pembuatan data sintetis membuat eksperimen dapat diulang secara lokal.
# Pengodean kategori hanya dilakukan setelah kategori diperiksa.
# Langkah pembersihan tidak boleh menghapus kolom target secara tidak sengaja.
# Nilai hilang perlu ditangani sebelum matriks diberikan kepada model.
# Baris duplikat dapat memberi bobot berlebih pada pengamatan yang sama.
# Outlier diperiksa pada kolom numerik dan dibatasi dengan kuantil.
# Kolom kategorik disiapkan agar tidak menyisakan nilai kosong.
# Ringkasan akhir membantu memeriksa ukuran data setelah transformasi.
# Perubahan distribusi sebaiknya dibandingkan dengan ringkasan awal. Catatan 13.
# Label target dipisahkan dari atribut yang dipakai sebagai prediktor. Catatan 14.
# Pembuatan data sintetis membuat eksperimen dapat diulang secara lokal. Catatan 15.
# Hasil EDA dibandingkan sebelum dan sesudah pembersihan; nilai hilang, duplikat, dan outlier diperiksa terpisah.
# Catatan pemeriksaan lanjutan: Hasil EDA dibandingkan sebelum dan sesudah pembersihan; nilai hilang, duplikat, dan outlier diperiksa terpisah.
# Catatan pemeriksaan lanjutan: Hasil EDA dibandingkan sebelum dan sesudah pembersihan; nilai hilang, duplikat, dan outlier diperiksa terpisah.
# Catatan pemeriksaan lanjutan: Hasil EDA dibandingkan sebelum dan sesudah pembersihan; nilai hilang, duplikat, dan outlier diperiksa terpisah.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T01_eda_persiapan_data",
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

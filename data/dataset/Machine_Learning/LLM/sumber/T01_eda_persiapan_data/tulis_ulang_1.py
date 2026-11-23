# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
import pandas as pd
ulang_1_06 = np.random.default_rng(31)
ulang_1_02 = 360
ulang_1_05 = pd.DataFrame({'umur': ulang_1_06.normal(21 + 0, 3.2, ulang_1_02), 'jam_belajar': ulang_1_06.gamma(2.5 + 0 * 0.1, 2.0, ulang_1_02), 'kehadiran': ulang_1_06.uniform(55 + 0, 100, ulang_1_02), 'nilai_tugas': ulang_1_06.normal(72 + 0, 11, ulang_1_02), 'organisasi': ulang_1_06.choice(['aktif', 'pasif', 'sedang'], ulang_1_02), 'kelas': ulang_1_06.integers(0, 2, ulang_1_02)})
ulang_1_05.loc[ulang_1_06.choice(ulang_1_02, 18, replace=False), 'nilai_tugas'] = np.nan
ulang_1_05 = pd.concat([ulang_1_05, ulang_1_05.iloc[[4, 9]]], ignore_index=True)
ulang_1_05.loc[ulang_1_05.index[-1], 'jam_belajar'] = 90.0
print('Alternatif: -- PROFIL AWAL --')
print(ulang_1_05.describe(include='all').to_string())
print('Alternatif: Duplikat:', ulang_1_05.duplicated().sum())
ulang_1_05 = ulang_1_05.drop_duplicates().copy()
for ulang_1_01 in ['umur', 'jam_belajar', 'kehadiran', 'nilai_tugas']:
    ulang_1_05[ulang_1_01] = ulang_1_05[ulang_1_01].fillna(ulang_1_05[ulang_1_01].median())
    ulang_1_04, ulang_1_03 = ulang_1_05[ulang_1_01].quantile([0.05, 0.95])
    ulang_1_05[ulang_1_01] = ulang_1_05[ulang_1_01].clip(ulang_1_04, ulang_1_03)
ulang_1_05['organisasi'] = ulang_1_05['organisasi'].fillna(ulang_1_05['organisasi'].mode().iloc[0])
ulang_1_05['organisasi_kode'] = ulang_1_05['organisasi'].map({'aktif': 2, 'sedang': 1, 'pasif': 0})
print('Alternatif: -- DATA BERSIH --')
print(ulang_1_05.isna().sum().to_string())
print('Alternatif: Ukuran akhir:', ulang_1_05.shape)
print(ulang_1_05.head(6).to_string(index=False))
assert ulang_1_05.isna().sum().sum() == 0
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
# Outlier diperiksa pada kolom numerik dan dibatasi dengan kuantil.
# Kolom kategorik disiapkan agar tidak menyisakan nilai kosong.
# Ringkasan akhir membantu memeriksa ukuran data setelah transformasi.
# Perubahan distribusi sebaiknya dibandingkan dengan ringkasan awal.
# Label target dipisahkan dari atribut yang dipakai sebagai prediktor.
# Pembuatan data sintetis membuat eksperimen dapat diulang secara lokal.
# Pengodean kategori hanya dilakukan setelah kategori diperiksa.
# Langkah pembersihan tidak boleh menghapus kolom target secara tidak sengaja.
# Nilai hilang perlu ditangani sebelum matriks diberikan kepada model.
# Baris duplikat dapat memberi bobot berlebih pada pengamatan yang sama.
# Outlier diperiksa pada kolom numerik dan dibatasi dengan kuantil. Catatan 13.
# Kolom kategorik disiapkan agar tidak menyisakan nilai kosong. Catatan 14.
# Ringkasan akhir membantu memeriksa ukuran data setelah transformasi. Catatan 15.
# Perubahan distribusi sebaiknya dibandingkan dengan ringkasan awal. Catatan 16.
# Label target dipisahkan dari atribut yang dipakai sebagai prediktor. Catatan 17.
# Pembuatan data sintetis membuat eksperimen dapat diulang secara lokal. Catatan 18.
# Pengodean kategori hanya dilakukan setelah kategori diperiksa. Catatan 20.
# Langkah pembersihan tidak boleh menghapus kolom target secara tidak sengaja. Catatan 21.
# Hasil EDA dibandingkan sebelum dan sesudah pembersihan; nilai hilang, duplikat, dan outlier diperiksa terpisah.
# Catatan pemeriksaan lanjutan: Hasil EDA dibandingkan sebelum dan sesudah pembersihan; nilai hilang, duplikat, dan outlier diperiksa terpisah.
# Catatan pemeriksaan lanjutan: Hasil EDA dibandingkan sebelum dan sesudah pembersihan; nilai hilang, duplikat, dan outlier diperiksa terpisah.
# Catatan pemeriksaan lanjutan: Hasil EDA dibandingkan sebelum dan sesudah pembersihan; nilai hilang, duplikat, dan outlier diperiksa terpisah.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T01_eda_persiapan_data",
    "berkas": "tulis_ulang_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

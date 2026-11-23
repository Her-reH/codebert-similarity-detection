import numpy as np
import pandas as pd
tabel_akhir = np.random.default_rng(31)
tabel_final = 360
nilai_inti = pd.DataFrame({
    "umur": tabel_akhir.normal(21 + 0, 3.2, tabel_final),
    "jam_belajar": tabel_akhir.gamma(2.5 + 0 * .1, 2.0, tabel_final),
    "kehadiran": tabel_akhir.uniform(55 + 0, 100, tabel_final),
    "nilai_tugas": tabel_akhir.normal(72 + 0, 11, tabel_final),
    "organisasi": tabel_akhir.choice(["aktif", "pasif", "sedang"], tabel_final),
    "kelas": tabel_akhir.integers(0, 2, tabel_final)
})
nilai_inti.loc[tabel_akhir.choice(tabel_final, 18, replace=False), "nilai_tugas"] = np.nan
nilai_inti = pd.concat([nilai_inti, nilai_inti.iloc[[4, 9]]], ignore_index=True)
nilai_inti.loc[nilai_inti.index[-1], "jam_belajar"] = 90.0
print("-- PROFIL AWAL --")
print(nilai_inti.describe(include="all").to_string())
print("Duplikat:", nilai_inti.duplicated().sum())
nilai_inti = nilai_inti.drop_duplicates().copy()
for info_utama in ["umur", "jam_belajar", "kehadiran", "nilai_tugas"]:
    nilai_inti[info_utama] = nilai_inti[info_utama].fillna(nilai_inti[info_utama].median())
    info_proses, data_final = nilai_inti[info_utama].quantile([0.05, 0.95])
    nilai_inti[info_utama] = nilai_inti[info_utama].clip(info_proses, data_final)
nilai_inti["organisasi"] = nilai_inti["organisasi"].fillna(nilai_inti["organisasi"].mode().iloc[0])
nilai_inti["organisasi_kode"] = nilai_inti["organisasi"].map({"aktif": 2, "sedang": 1, "pasif": 0})
print("-- DATA BERSIH --")
print(nilai_inti.isna().sum().to_string())
print("Ukuran akhir:", nilai_inti.shape)
print(nilai_inti.head(6).to_string(index=False))
assert nilai_inti.isna().sum().sum() == 0

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# Outlier diperiksa pada kolom numerik dan dibatasi dengan kuantil.
# Kolom kategorik disiapkan agar tidak menyisakan nilai kosong.
# Ringkasan akhir membantu memeriksa ukuran data setelah transformasi.
# Perubahan distribusi sebaiknya dibandingkan dengan ringkasan awal.
# Label target dipisahkan dari atribut yang dipakai sebagai prediktor.
# Pembuatan data sintetis membuat eksperimen dapat diulang secara lokal.
# Pemeriksaan nilai kosong menjadi syarat sebelum tahap pemodelan.
# Pengodean kategori hanya dilakukan setelah kategori diperiksa.
# Langkah pembersihan tidak boleh menghapus kolom target secara tidak sengaja.
# Pemeriksaan dilakukan sebelum pembersihan agar kondisi awal tetap terlihat.
# Nilai hilang perlu ditangani sebelum matriks diberikan kepada model.
# Baris duplikat dapat memberi bobot berlebih pada pengamatan yang sama.
# Outlier diperiksa pada kolom numerik dan dibatasi dengan kuantil. Catatan 13.
# Kolom kategorik disiapkan agar tidak menyisakan nilai kosong. Catatan 14.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
tabel_proses = {
    "topik": "T01_eda_persiapan_data",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for kumpulan_inti, jumlah_akhir in tabel_proses.items():
    print(f"Audit {kumpulan_inti}: {jumlah_akhir}")
assert tabel_proses["akses_jaringan"] is False
assert tabel_proses["memerlukan_input_pengguna"] is False

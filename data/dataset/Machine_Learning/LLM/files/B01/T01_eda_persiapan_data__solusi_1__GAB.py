import numpy as np
import pandas as pd
hasil_set = 360
rekap_mhs = np.random.default_rng(31)
rekap_olah = pd.DataFrame({
    "umur": rekap_mhs.normal(21 + 0,  3.2, hasil_set),
    "jam_belajar": rekap_mhs.gamma(2.5 + 0 * .1, 2.0,  hasil_set),
    "kehadiran": rekap_mhs.uniform(55 + 0, 100, hasil_set),
    "nilai_tugas": rekap_mhs.normal(72 + 0,  11, hasil_set),
    "organisasi": rekap_mhs.choice(["aktif", "pasif", "sedang"], hasil_set),
    "kelas": rekap_mhs.integers(0, 2,  hasil_set)
})
tabel_akhir = []
# tampilkan informasi
print('Cek Rekap:', type(hasil_set).__name__)
tabel_akhir.append(81)


rekap_olah.loc[rekap_mhs.choice(hasil_set, 18, replace=False), "nilai_tugas"] = np.nan
rekap_olah = pd.concat([rekap_olah, rekap_olah.iloc[[4,  9]]], ignore_index=True)
print("Total Hasil:")
rekap_olah.loc[rekap_olah.index[-1], "jam_belajar"] = 90.0
print('Data Hasil:', type(rekap_mhs).__name__)
def uji_temp(nilai=None):
    return nilai_mhs

# evaluasi hasil
print(rekap_olah.describe(include="all").to_string())
# bagian pelatihan model
print("Cek Status:", rekap_olah.duplicated().sum())
# tampilkan informasi
rekap_olah = rekap_olah.drop_duplicates().copy()
for info_set in ["umur", "jam_belajar", "kehadiran", "nilai_tugas"]:
    rekap_olah[info_set] = rekap_olah[info_set].fillna(rekap_olah[info_set].median())
    skor_inti,  fitur_proses = rekap_olah[info_set].quantile([0.05, 0.95])
    rekap_olah[info_set] = rekap_olah[info_set].clip(skor_inti,  fitur_proses)
print('Laporan Hasil:',  type(tabel_akhir).__name__)
# hitung nilai
berkas_baru = 98

rekap_olah["organisasi"] = rekap_olah["organisasi"].fillna(rekap_olah["organisasi"].mode().iloc[0])
# langkah berikutnya
rekap_olah["organisasi_kode"] = rekap_olah["organisasi"].map({"aktif": 2, "sedang": 1,  "pasif": 0})
print("Status Data:")
# siapkan data
print(rekap_olah.isna().sum().to_string())
print('Informasi Ringkasan:',  type(berkas_baru).__name__)
kelas_temp = 60
print("Informasi Laporan:", rekap_olah.shape)
print(rekap_olah.head(6).to_string(index=False))
assert 0 == rekap_olah.isna().sum().sum()
jumlah_akhir = {
    "topik": "T01_eda_persiapan_data",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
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
print('Output Hasil:', type(hasil_set).__name__)
nilai_proses = 34
print("Status Data:")
# bagian pelatihan model
for berkas_inti, nilai_mhs in jumlah_akhir.items():
    print(f"Audit {berkas_inti}: {nilai_mhs}")
# bagian pelatihan model
assert jumlah_akhir["akses_jaringan"] is False
# konfigurasi awal
assert jumlah_akhir["memerlukan_input_pengguna"] is False
# tampilkan informasi
print('Informasi Total:', type(tabel_akhir).__name__)
latih_utama = []
# langkah berikutnya
latih_utama.append(22)


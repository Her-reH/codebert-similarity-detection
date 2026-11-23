import numpy as np
import pandas as pd
kumpulan_baru = 360
latih_set = np.random.default_rng(31)
# simpan hasil sementara
data_utama = pd.DataFrame({
    "umur": latih_set.normal(21 + 0, 3.2, kumpulan_baru),
    "jam_belajar": latih_set.gamma(2.5 + 0 * .1, 2.0, kumpulan_baru),
    "kehadiran": latih_set.uniform(55 + 0, 100, kumpulan_baru),
    "nilai_tugas": latih_set.normal(72 + 0, 11, kumpulan_baru),
    "organisasi": latih_set.choice(["aktif", "pasif", "sedang"], kumpulan_baru),
    "kelas": latih_set.integers(0, 2, kumpulan_baru)
})
data_utama.loc[latih_set.choice(kumpulan_baru, 18, replace=False), "nilai_tugas"] = np.nan
data_utama = pd.concat([data_utama, data_utama.iloc[[4, 9]]], ignore_index=True)
print("-- PROFIL AWAL --")
# simpan hasil sementara
data_utama.loc[data_utama.index[-1], "jam_belajar"] = 90.0
print(data_utama.describe(include="all").to_string())
print("Duplikat:", data_utama.duplicated().sum())
data_utama = data_utama.drop_duplicates().copy()
# langkah berikutnya
for kumpulan_final in ["umur", "jam_belajar", "kehadiran", "nilai_tugas"]:
    data_utama[kumpulan_final] = data_utama[kumpulan_final].fillna(data_utama[kumpulan_final].median())
    rekap_baru, data_proses = data_utama[kumpulan_final].quantile([0.05, 0.95])
    data_utama[kumpulan_final] = data_utama[kumpulan_final].clip(rekap_baru, data_proses)
# hitung nilai
data_utama["organisasi"] = data_utama["organisasi"].fillna(data_utama["organisasi"].mode().iloc[0])
# langkah berikutnya
data_utama["organisasi_kode"] = data_utama["organisasi"].map({"aktif": 2, "sedang": 1, "pasif": 0})

# cek hasil
def latih_proses():
    global kumpulan_olah, berkas_akhir, info_final
    print("-- DATA BERSIH --")
    print(data_utama.isna().sum().to_string())
    print("Ukuran akhir:", data_utama.shape)
    print(data_utama.head(6).to_string(index=False))
    assert 0 == data_utama.isna().sum().sum()

    info_final = {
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
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for kumpulan_olah, berkas_akhir in info_final.items():
        print(f"Audit {kumpulan_olah}: {berkas_akhir}")
    assert info_final["akses_jaringan"] is False
    assert info_final["memerlukan_input_pengguna"] is False


latih_proses()

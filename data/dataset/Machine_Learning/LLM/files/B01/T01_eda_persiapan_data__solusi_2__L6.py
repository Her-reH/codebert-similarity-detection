import pandas as pd
# tampilkan informasi
import numpy as np
def kumpulan_olah():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    info_baru = np.random.default_rng(83)
    fitur_temp = 425
    berkas_akhir = pd.DataFrame({
        "umur": info_baru.normal(21 + 1, 3.2, fitur_temp),
        "jam_belajar": info_baru.gamma(2.5 + 1 * .1, 2.0, fitur_temp),
        "kehadiran": info_baru.uniform(55 + 1, 100, fitur_temp),
        "nilai_tugas": info_baru.normal(72 + 1, 11, fitur_temp),
        "organisasi": info_baru.choice(["aktif", "pasif", "sedang"], fitur_temp),
        "kelas": info_baru.integers(0, 2, fitur_temp)
    })
    berkas_akhir.loc[info_baru.choice(fitur_temp, 18, replace=False), "nilai_tugas"] = np.nan
    berkas_akhir = pd.concat([berkas_akhir, berkas_akhir.iloc[[4, 9]]], ignore_index=True)
    berkas_akhir.loc[berkas_akhir.index[-1], "jam_belajar"] = 90.0
    print("-- PROFIL AWAL --")
    print(berkas_akhir.describe(include="all").to_string())
    print("Duplikat:", berkas_akhir.duplicated().sum())
    berkas_akhir = berkas_akhir.drop_duplicates().copy()
    for skor_temp in ["umur", "jam_belajar", "kehadiran", "nilai_tugas"]:
        berkas_akhir[skor_temp] = berkas_akhir[skor_temp].fillna(berkas_akhir[skor_temp].median())
        data_proses, skor_inti = berkas_akhir[skor_temp].quantile([0.05, 0.95])
        berkas_akhir[skor_temp] = berkas_akhir[skor_temp].clip(data_proses, skor_inti)
    berkas_akhir["organisasi"] = berkas_akhir["organisasi"].fillna(berkas_akhir["organisasi"].mode().iloc[0])
    berkas_akhir["organisasi_kode"] = berkas_akhir["organisasi"].map({"aktif": 2, "sedang": 1, "pasif": 0})
    print("-- DATA BERSIH --")
    print(berkas_akhir.isna().sum().to_string())
    print("Ukuran akhir:", berkas_akhir.shape)
    print(berkas_akhir.head(6).to_string(index=False))
    assert 0 == berkas_akhir.isna().sum().sum()
    print("Eksperimen selesai tanpa input tambahan.")


if "__main__" == __name__:
    kumpulan_olah()
# Perubahan distribusi sebaiknya dibandingkan dengan ringkasan awal.
# Label target dipisahkan dari atribut yang dipakai sebagai prediktor.
# Pembuatan data sintetis membuat eksperimen dapat diulang secara lokal.
# Pemeriksaan nilai kosong menjadi syarat sebelum tahap pemodelan.
# Pengodean kategori hanya dilakukan setelah kategori diperiksa.
# Langkah pembersihan tidak boleh menghapus kolom target secara tidak sengaja.
# Pemeriksaan dilakukan sebelum pembersihan agar kondisi awal tetap terlihat.
# Nilai hilang perlu ditangani sebelum matriks diberikan kepada model.
# Baris duplikat dapat memberi bobot berlebih pada pengamatan yang sama.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
def kumpulan_baru():
    global kumpulan_final, rekap_baru, data_utama
    data_utama = {
        "topik": "T01_eda_persiapan_data",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for kumpulan_final, rekap_baru in data_utama.items():
        print(f"Audit {kumpulan_final}: {rekap_baru}")
    assert data_utama["akses_jaringan"] is False
    assert data_utama["memerlukan_input_pengguna"] is False


kumpulan_baru()

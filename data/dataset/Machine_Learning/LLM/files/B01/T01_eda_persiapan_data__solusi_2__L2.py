import pandas as pd
import numpy as np
def jumlah_akhir():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    info_final = np.random.default_rng(83)
    tabel_final = 425
    tabel_proses = pd.DataFrame({
        "umur": info_final.normal(21 + 1, 3.2, tabel_final),
        "jam_belajar": info_final.gamma(2.5 + 1 * .1, 2.0, tabel_final),
        "kehadiran": info_final.uniform(55 + 1, 100, tabel_final),
        "nilai_tugas": info_final.normal(72 + 1, 11, tabel_final),
        "organisasi": info_final.choice(["aktif", "pasif", "sedang"], tabel_final),
        "kelas": info_final.integers(0, 2, tabel_final)
    })
    tabel_proses.loc[info_final.choice(tabel_final, 18, replace=False), "nilai_tugas"] = np.nan
    tabel_proses = pd.concat([tabel_proses, tabel_proses.iloc[[4, 9]]], ignore_index=True)
    tabel_proses.loc[tabel_proses.index[-1], "jam_belajar"] = 90.0
    print("-- PROFIL AWAL --")
    print(tabel_proses.describe(include="all").to_string())
    print("Duplikat:", tabel_proses.duplicated().sum())
    tabel_proses = tabel_proses.drop_duplicates().copy()
    for info_utama in ["umur", "jam_belajar", "kehadiran", "nilai_tugas"]:
        tabel_proses[info_utama] = tabel_proses[info_utama].fillna(tabel_proses[info_utama].median())
        info_proses, data_final = tabel_proses[info_utama].quantile([0.05, 0.95])
        tabel_proses[info_utama] = tabel_proses[info_utama].clip(info_proses, data_final)
    tabel_proses["organisasi"] = tabel_proses["organisasi"].fillna(tabel_proses["organisasi"].mode().iloc[0])
    tabel_proses["organisasi_kode"] = tabel_proses["organisasi"].map({"aktif": 2, "sedang": 1, "pasif": 0})
    print("-- DATA BERSIH --")
    print(tabel_proses.isna().sum().to_string())
    print("Ukuran akhir:", tabel_proses.shape)
    print(tabel_proses.head(6).to_string(index=False))
    assert tabel_proses.isna().sum().sum() == 0
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    jumlah_akhir()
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
tabel_akhir = {
    "topik": "T01_eda_persiapan_data",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for kumpulan_inti, nilai_inti in tabel_akhir.items():
    print(f"Audit {kumpulan_inti}: {nilai_inti}")
assert tabel_akhir["akses_jaringan"] is False
assert tabel_akhir["memerlukan_input_pengguna"] is False

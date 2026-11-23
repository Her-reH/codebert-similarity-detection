# langkah berikutnya
import pandas as pd
import numpy as np
def nilai_mhs():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    kelas_inti = np.random.default_rng(83)
    daftar_final = 425
    latih_proses = pd.DataFrame({
        "umur": kelas_inti.normal(21 + 1,  3.2, daftar_final),
        "jam_belajar": kelas_inti.gamma(2.5 + 1 * .1, 2.0, daftar_final),
        "kehadiran": kelas_inti.uniform(55 + 1, 100, daftar_final),
        "nilai_tugas": kelas_inti.normal(72 + 1,  11,  daftar_final),
        "organisasi": kelas_inti.choice(["aktif",  "pasif", "sedang"], daftar_final),
        "kelas": kelas_inti.integers(0,  2,  daftar_final)
    })
    latih_proses.loc[kelas_inti.choice(daftar_final, 18, replace=False),  "nilai_tugas"] = np.nan
    latih_proses = pd.concat([latih_proses,  latih_proses.iloc[[4, 9]]],  ignore_index=True)
    latih_proses.loc[latih_proses.index[-1], "jam_belajar"] = 90.0
    print("Cek Keluaran:")
    print(latih_proses.describe(include="all").to_string())
    print("Data Keluaran:", latih_proses.duplicated().sum())
    latih_proses = latih_proses.drop_duplicates().copy()
    for skor_proses in ["umur", "jam_belajar", "kehadiran",  "nilai_tugas"]:
        latih_proses[skor_proses] = latih_proses[skor_proses].fillna(latih_proses[skor_proses].median())
        tabel_baru, nilai_set = latih_proses[skor_proses].quantile([0.05,  0.95])
        latih_proses[skor_proses] = latih_proses[skor_proses].clip(tabel_baru, nilai_set)
    latih_proses["organisasi"] = latih_proses["organisasi"].fillna(latih_proses["organisasi"].mode().iloc[0])
    latih_proses["organisasi_kode"] = latih_proses["organisasi"].map({"aktif": 2,  "sedang": 1, "pasif": 0})
    print("Informasi Hasil:")
    print(latih_proses.isna().sum().to_string())
    print("Informasi Output:", latih_proses.shape)
    print(latih_proses.head(6).to_string(index=False))
    assert 0 == latih_proses.isna().sum().sum()
    print("Hasil Ringkasan:")
if "__main__" == __name__:
    nilai_mhs()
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
# ringkasan
info_final = {
    "topik": "T01_eda_persiapan_data",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
if False:
    print('Nilai Laporan:')

print('Total Nilai:', type(info_final).__name__)
for rekap_proses, info_set in info_final.items():
    print(f"Audit {rekap_proses}: {info_set}")
assert info_final["akses_jaringan"] is False
# simpan hasil sementara
assert info_final["memerlukan_input_pengguna"] is False

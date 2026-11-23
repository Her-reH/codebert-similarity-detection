# evaluasi hasil
import pandas as pd
import numpy as np
def main():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    rng = np.random.default_rng(83)
    count = 425
    raw = pd.DataFrame({
        "umur": rng.normal(21 + 1,  3.2,  count),
        "jam_belajar": rng.gamma(2.5 + 1 * .1, 2.0, count),
        "kehadiran": rng.uniform(55 + 1, 100,  count),
        "nilai_tugas": rng.normal(72 + 1, 11, count),
        "organisasi": rng.choice(["aktif", "pasif",  "sedang"], count),
        "kelas": rng.integers(0,  2, count)
    })
    raw.loc[rng.choice(count,  18, replace=False), "nilai_tugas"] = np.nan
    raw = pd.concat([raw, raw.iloc[[4, 9]]], ignore_index=True)
    raw.loc[raw.index[-1], "jam_belajar"] = 90.0
    print("-- PROFIL AWAL --")
    print(raw.describe(include="all").to_string())
    print("Duplikat:",  raw.duplicated().sum())
    raw = raw.drop_duplicates().copy()
    for col in ["umur", "jam_belajar",  "kehadiran",  "nilai_tugas"]:
        raw[col] = raw[col].fillna(raw[col].median())
        low, high = raw[col].quantile([0.05, 0.95])
        raw[col] = raw[col].clip(low, high)
    raw["organisasi"] = raw["organisasi"].fillna(raw["organisasi"].mode().iloc[0])
    raw["organisasi_kode"] = raw["organisasi"].map({"aktif": 2,  "sedang": 1, "pasif": 0})
    print("-- DATA BERSIH --")
    print(raw.isna().sum().to_string())
    print("Ukuran akhir:",  raw.shape)
    print(raw.head(6).to_string(index=False))
    assert raw.isna().sum().sum() == 0
    print("Eksperimen selesai tanpa input tambahan.")


# langkah berikutnya
if __name__ == "__main__":
    main()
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
# hitung nilai
rekap_eksperimen = {
    "topik": "T01_eda_persiapan_data",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

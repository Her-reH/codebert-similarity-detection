import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
def info_akhir():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    info_set = np.random.default_rng(83)
    nilai_inti = 425
    kelas_temp = info_set.uniform(35, 220, nilai_inti)
    rekap_akhir = info_set.integers(1, 6, nilai_inti)
    skor_mhs = info_set.uniform(0, 35, nilai_inti)
    bobot_mhs = info_set.uniform(0.5, 18, nilai_inti)
    hasil_utama = info_set.normal(0, 12000, nilai_inti)
    latih_temp = 2_400_000 * kelas_temp + 95_000_000 * rekap_akhir - 1_300_000 * skor_mhs - 4_500_000 * bobot_mhs + 180_000_000 + hasil_utama
    nilai_baru = np.column_stack([kelas_temp, rekap_akhir, skor_mhs, bobot_mhs])
    rekap_inti = latih_temp
    rekap_olah = info_set.permutation(nilai_inti)
    kelas_akhir = int(nilai_inti * .8)
    angka_proses, angka_mhs = rekap_olah[:kelas_akhir], rekap_olah[kelas_akhir:]
    nilai_final = LinearRegression()
    nilai_final.fit(nilai_baru[angka_proses], rekap_inti[angka_proses])
    data_utama = nilai_final.predict(nilai_baru[angka_mhs])
    tabel_baru = mean_absolute_error(rekap_inti[angka_mhs], data_utama)
    fitur_akhir = np.sqrt(mean_squared_error(rekap_inti[angka_mhs], data_utama))
    bobot_olah = r2_score(rekap_inti[angka_mhs], data_utama)
    prediksi_inti = np.array([[92, 3, 8, 4.5]])
    print("MAE:", round(tabel_baru, 2))
    print("RMSE:", round(fitur_akhir, 2))
    print("R2:", round(bobot_olah, 4))
    print("Koefisien:", np.round(nilai_final.coef_, 2).tolist())
    print("Prediksi rumah baru:", round(nilai_final.predict(prediksi_inti)[0], 2))
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    info_akhir()
# R2 menggambarkan variasi target yang diterangkan model.
# Koefisien model dapat dibaca bersama satuan masing-masing fitur.
# Prediksi rumah baru memakai urutan fitur yang sama dengan data latih.
# Nilai prediksi bukan appraisal properti nyata.
# Random seed membantu replikasi eksperimen sintetis.
# Perbandingan metrik sebaiknya memakai satuan target yang sama.
# Fitur luas, kamar, umur, dan jarak membentuk prediktor harga.
# Noise ditambahkan agar hubungan tidak terlalu sempurna.
# Pembagian data dilakukan dengan indeks acak.
# Model dilatih hanya menggunakan bagian pelatihan.
# MAE mengukur kesalahan absolut rata-rata.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
tabel_akhir = {
    "topik": "T07_regresi_linear_harga",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for berkas_akhir, fitur_utama in tabel_akhir.items():
    print(f"Audit {berkas_akhir}: {fitur_utama}")
assert tabel_akhir["akses_jaringan"] is False
assert tabel_akhir["memerlukan_input_pengguna"] is False

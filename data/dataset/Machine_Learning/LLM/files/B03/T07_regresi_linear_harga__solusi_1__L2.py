import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
fitur_akhir = np.random.default_rng(31)
info_set = 360
kelas_temp = fitur_akhir.uniform(35, 220, info_set)
rekap_akhir = fitur_akhir.integers(1, 6, info_set)
angka_proses = fitur_akhir.uniform(0, 35, info_set)
bobot_mhs = fitur_akhir.uniform(0.5, 18, info_set)
fitur_utama = fitur_akhir.normal(0, 12000, info_set)
latih_temp = 2_400_000 * kelas_temp + 95_000_000 * rekap_akhir - 1_300_000 * angka_proses - 4_500_000 * bobot_mhs + 180_000_000 + fitur_utama
nilai_baru = np.column_stack([kelas_temp, rekap_akhir, angka_proses, bobot_mhs])
skor_mhs = latih_temp
hasil_utama = fitur_akhir.permutation(info_set)
kelas_akhir = int(info_set * .8)
angka_mhs, nilai_inti = hasil_utama[:kelas_akhir], hasil_utama[kelas_akhir:]
bobot_olah = LinearRegression()
bobot_olah.fit(nilai_baru[angka_mhs], skor_mhs[angka_mhs])
data_utama = bobot_olah.predict(nilai_baru[nilai_inti])
tabel_baru = mean_absolute_error(skor_mhs[nilai_inti], data_utama)
tabel_akhir = np.sqrt(mean_squared_error(skor_mhs[nilai_inti], data_utama))
rekap_olah = r2_score(skor_mhs[nilai_inti], data_utama)
info_akhir = np.array([[92, 3, 8, 4.5]])
print("MAE:", round(tabel_baru, 2))
print("RMSE:", round(tabel_akhir, 2))
print("R2:", round(rekap_olah, 4))
print("Koefisien:", np.round(bobot_olah.coef_, 2).tolist())
print("Prediksi rumah baru:", round(bobot_olah.predict(info_akhir)[0], 2))

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# Model dilatih hanya menggunakan bagian pelatihan.
# MAE mengukur kesalahan absolut rata-rata.
# RMSE memberi penalti lebih besar pada kesalahan yang besar.
# R2 menggambarkan variasi target yang diterangkan model.
# Koefisien model dapat dibaca bersama satuan masing-masing fitur.
# Prediksi rumah baru memakai urutan fitur yang sama dengan data latih.
# Nilai prediksi bukan appraisal properti nyata.
# Random seed membantu replikasi eksperimen sintetis.
# Perbandingan metrik sebaiknya memakai satuan target yang sama.
# Fitur luas, kamar, umur, dan jarak membentuk prediktor harga.
# Noise ditambahkan agar hubungan tidak terlalu sempurna.
# Pembagian data dilakukan dengan indeks acak.
# Model dilatih hanya menggunakan bagian pelatihan. Catatan 13.
# MAE mengukur kesalahan absolut rata-rata. Catatan 14.
# RMSE memberi penalti lebih besar pada kesalahan yang besar. Catatan 15.
# R2 menggambarkan variasi target yang diterangkan model. Catatan 16.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
nilai_final = {
    "topik": "T07_regresi_linear_harga",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for berkas_akhir, prediksi_inti in nilai_final.items():
    print(f"Audit {berkas_akhir}: {prediksi_inti}")
assert nilai_final["akses_jaringan"] is False
assert nilai_final["memerlukan_input_pengguna"] is False

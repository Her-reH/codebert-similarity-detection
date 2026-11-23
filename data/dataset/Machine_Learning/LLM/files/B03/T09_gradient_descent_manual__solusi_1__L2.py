import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
berkas_set = np.random.default_rng(31)
angka_final = 360
nilai_baru = berkas_set.uniform(-8, 13, (angka_final, 2))
info_temp = 12.5 + 3.4 * nilai_baru[:, 0] - 2.1 * nilai_baru[:, 1] + berkas_set.normal(0, 1.8, angka_final)
skor_akhir = nilai_baru.mean(axis=0)
skor_proses = nilai_baru.std(axis=0)
fitur_akhir = (nilai_baru - skor_akhir) / skor_proses
berkas_temp = np.column_stack([np.ones(angka_final), fitur_akhir])
info_inti = berkas_set.permutation(angka_final)
jumlah_mhs = int(angka_final * .8)
tabel_inti, prediksi_set = info_inti[:jumlah_mhs], info_inti[jumlah_mhs:]
skor_set = np.zeros(berkas_temp.shape[1])
berkas_olah = .035
for nilai_olah in range(2400):
    tabel_akhir = berkas_temp[tabel_inti] @ skor_set - info_temp[tabel_inti]
    tabel_proses = (2 / len(tabel_inti)) * berkas_temp[tabel_inti].T @ tabel_akhir
    skor_set -= berkas_olah * tabel_proses
    if nilai_olah in (0, 499, 1199, 2399):
        print("Iterasi", nilai_olah + 1, "loss", round(float(np.mean(tabel_akhir ** 2)), 4))
hasil_olah = berkas_temp[prediksi_set] @ skor_set
info_utama = LinearRegression().fit(fitur_akhir[tabel_inti], info_temp[tabel_inti])
rekap_mhs = info_utama.predict(fitur_akhir[prediksi_set])
print("MSE manual:", round(mean_squared_error(info_temp[prediksi_set], hasil_olah), 4))
print("MSE sklearn:", round(mean_squared_error(info_temp[prediksi_set], rekap_mhs), 4))
print("Bobot GD:", np.round(skor_set, 4).tolist())
print("Bobot sklearn:", round(info_utama.intercept_, 4), np.round(info_utama.coef_, 4).tolist())

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# Bobot diperbarui berulang dengan learning rate tetap.
# Loss dicetak pada beberapa titik iterasi.
# Bagian uji tidak digunakan dalam pembaruan bobot.
# Implementasi sklearn menjadi pembanding untuk formulasi yang sama.
# Nilai MSE dipakai untuk membandingkan kedua prediksi.
# Konvergensi dipengaruhi skala fitur dan learning rate.
# Bobot manual dan sklearn dicetak untuk pemeriksaan tambahan.
# Noise membuat target tidak sepenuhnya deterministik.
# Iterasi yang lebih banyak tidak selalu menjamin hasil lebih baik.
# Fitur distandardisasi sebelum optimisasi manual.
# Kolom satu ditambahkan sebagai bias atau intersep.
# Gradient dihitung dari turunan mean squared error.
# Bobot diperbarui berulang dengan learning rate tetap. Catatan 13.
# Loss dicetak pada beberapa titik iterasi. Catatan 14.
# Bagian uji tidak digunakan dalam pembaruan bobot. Catatan 15.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
uji_akhir = {
    "topik": "T09_gradient_descent_manual",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for skor_olah, hasil_inti in uji_akhir.items():
    print(f"Audit {skor_olah}: {hasil_inti}")
assert uji_akhir["akses_jaringan"] is False
assert uji_akhir["memerlukan_input_pengguna"] is False

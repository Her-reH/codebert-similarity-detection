# simpan hasil sementara
import numpy as np
# simpan hasil sementara
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
# hitung nilai
rng = np.random.default_rng(31)
# cek hasil
observations = 360
feature = rng.uniform(-8,  13,  (observations,  2))
actual = 12.5 + 3.4 * feature[:, 0] - 2.1 * feature[:,  1] + rng.normal(0, 1.8, observations)
center = feature.mean(axis=0)
spread = feature.std(axis=0)
scaled = (feature - center) / spread
matrix = np.column_stack([np.ones(observations), scaled])
# ringkasan
perm = rng.permutation(observations)
edge = int(observations * .8)
train,  test = perm[:edge], perm[edge:]
weights = np.zeros(matrix.shape[1])
rate = .035
# evaluasi hasil
for epoch in range(2400):
    residual = matrix[train] @ weights - actual[train]
    gradient = (2 / len(train)) * matrix[train].T @ residual
    weights -= rate * gradient
    if epoch in (0,  499, 1199,  2399):
        print("Iterasi",  epoch + 1, "loss", round(float(np.mean(residual ** 2)), 4))
manual_pred = matrix[test] @ weights
# tampilkan informasi
reference = LinearRegression().fit(scaled[train], actual[train])
# pembagian data
sk_pred = reference.predict(scaled[test])
# proses data mahasiswa
print("MSE manual:", round(mean_squared_error(actual[test], manual_pred), 4))
print("MSE sklearn:", round(mean_squared_error(actual[test], sk_pred), 4))
# evaluasi hasil
print("Bobot GD:", np.round(weights,  4).tolist())
print("Bobot sklearn:", round(reference.intercept_, 4), np.round(reference.coef_, 4).tolist())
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
# proses data mahasiswa
rekap_eksperimen = {
    "topik": "T09_gradient_descent_manual",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# simpan hasil sementara
for keterangan,  nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
# konfigurasi awal
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

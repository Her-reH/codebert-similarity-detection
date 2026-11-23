# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
ulang_1_14 = np.random.default_rng(31)
ulang_1_09 = 360
ulang_1_05 = ulang_1_14.uniform(-8, 13, (ulang_1_09, 2))
ulang_1_01 = 12.5 + 3.4 * ulang_1_05[:, 0] - 2.1 * ulang_1_05[:, 1] + ulang_1_14.normal(0, 1.8, ulang_1_09)
ulang_1_02 = ulang_1_05.mean(axis=0)
ulang_1_17 = ulang_1_05.std(axis=0)
ulang_1_15 = (ulang_1_05 - ulang_1_02) / ulang_1_17
ulang_1_08 = np.column_stack([np.ones(ulang_1_09), ulang_1_15])
ulang_1_10 = ulang_1_14.permutation(ulang_1_09)
ulang_1_03 = int(ulang_1_09 * 0.8)
ulang_1_19, ulang_1_18 = (ulang_1_10[:ulang_1_03], ulang_1_10[ulang_1_03:])
ulang_1_20 = np.zeros(ulang_1_08.shape[1])
ulang_1_11 = 0.035
for ulang_1_04 in range(2400):
    ulang_1_13 = ulang_1_08[ulang_1_19] @ ulang_1_20 - ulang_1_01[ulang_1_19]
    ulang_1_06 = 2 / len(ulang_1_19) * ulang_1_08[ulang_1_19].T @ ulang_1_13
    ulang_1_20 -= ulang_1_11 * ulang_1_06
    if ulang_1_04 in (0, 499, 1199, 2399):
        print('Alternatif: Iterasi', ulang_1_04 + 1, 'Alternatif: loss', round(float(np.mean(ulang_1_13 ** 2)), 4))
ulang_1_07 = ulang_1_08[ulang_1_18] @ ulang_1_20
ulang_1_12 = LinearRegression().fit(ulang_1_15[ulang_1_19], ulang_1_01[ulang_1_19])
ulang_1_16 = ulang_1_12.predict(ulang_1_15[ulang_1_18])
print('Alternatif: MSE manual:', round(mean_squared_error(ulang_1_01[ulang_1_18], ulang_1_07), 4))
print('Alternatif: MSE sklearn:', round(mean_squared_error(ulang_1_01[ulang_1_18], ulang_1_16), 4))
print('Alternatif: Bobot GD:', np.round(ulang_1_20, 4).tolist())
print('Alternatif: Bobot sklearn:', round(ulang_1_12.intercept_, 4), np.round(ulang_1_12.coef_, 4).tolist())
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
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
# Gradient descent manual memakai fitur terstandar dan dibandingkan dengan implementasi sklearn.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T09_gradient_descent_manual",
    "berkas": "tulis_ulang_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

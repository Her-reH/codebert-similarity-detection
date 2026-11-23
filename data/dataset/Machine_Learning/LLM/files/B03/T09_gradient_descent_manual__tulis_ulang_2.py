# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

def ulang_2_07():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_15 = np.random.default_rng(83)
    ulang_2_10 = 425
    ulang_2_05 = ulang_2_15.uniform(-8, 13, (ulang_2_10, 2))
    ulang_2_01 = 12.5 + 3.4 * ulang_2_05[:, 0] - 2.1 * ulang_2_05[:, 1] + ulang_2_15.normal(0, 1.8, ulang_2_10)
    ulang_2_02 = ulang_2_05.mean(axis=0)
    ulang_2_18 = ulang_2_05.std(axis=0)
    ulang_2_16 = (ulang_2_05 - ulang_2_02) / ulang_2_18
    ulang_2_09 = np.column_stack([np.ones(ulang_2_10), ulang_2_16])
    ulang_2_11 = ulang_2_15.permutation(ulang_2_10)
    ulang_2_03 = int(ulang_2_10 * 0.8)
    ulang_2_20, ulang_2_19 = (ulang_2_11[:ulang_2_03], ulang_2_11[ulang_2_03:])
    ulang_2_21 = np.zeros(ulang_2_09.shape[1])
    ulang_2_12 = 0.035
    for ulang_2_04 in range(2400):
        ulang_2_14 = ulang_2_09[ulang_2_20] @ ulang_2_21 - ulang_2_01[ulang_2_20]
        ulang_2_06 = 2 / len(ulang_2_20) * ulang_2_09[ulang_2_20].T @ ulang_2_14
        ulang_2_21 -= ulang_2_12 * ulang_2_06
        if ulang_2_04 in (0, 499, 1199, 2399):
            print('Alternatif: Iterasi', ulang_2_04 + 1, 'Alternatif: loss', round(float(np.mean(ulang_2_14 ** 2)), 4))
    ulang_2_08 = ulang_2_09[ulang_2_19] @ ulang_2_21
    ulang_2_13 = LinearRegression().fit(ulang_2_16[ulang_2_20], ulang_2_01[ulang_2_20])
    ulang_2_17 = ulang_2_13.predict(ulang_2_16[ulang_2_19])
    print('Alternatif: MSE manual:', round(mean_squared_error(ulang_2_01[ulang_2_19], ulang_2_08), 4))
    print('Alternatif: MSE sklearn:', round(mean_squared_error(ulang_2_01[ulang_2_19], ulang_2_17), 4))
    print('Alternatif: Bobot GD:', np.round(ulang_2_21, 4).tolist())
    print('Alternatif: Bobot sklearn:', round(ulang_2_13.intercept_, 4), np.round(ulang_2_13.coef_, 4).tolist())
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_07()
# Implementasi sklearn menjadi pembanding untuk formulasi yang sama.
# Nilai MSE dipakai untuk membandingkan kedua prediksi.
# Konvergensi dipengaruhi skala fitur dan learning rate.
# Bobot manual dan sklearn dicetak untuk pemeriksaan tambahan.
# Noise membuat target tidak sepenuhnya deterministik.
# Iterasi yang lebih banyak tidak selalu menjamin hasil lebih baik.
# Fitur distandardisasi sebelum optimisasi manual.
# Kolom satu ditambahkan sebagai bias atau intersep.
# Gradient dihitung dari turunan mean squared error.
# Bobot diperbarui berulang dengan learning rate tetap.
# Gradient descent manual memakai fitur terstandar dan dibandingkan dengan implementasi sklearn.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T09_gradient_descent_manual",
    "berkas": "tulis_ulang_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

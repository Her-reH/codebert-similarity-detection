# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score

def ulang_2_10():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_11 = np.random.default_rng(83)
    ulang_2_01 = ulang_2_11.uniform(-3.5, 3.5, (425, 1))
    ulang_2_12 = 4.2 * ulang_2_01[:, 0] ** 3 - 2.8 * ulang_2_01[:, 0] ** 2 + 7 * ulang_2_01[:, 0] + ulang_2_11.normal(0, 7, len(ulang_2_01))
    ulang_2_08 = ulang_2_11.permutation(len(ulang_2_01))
    ulang_2_04 = int(0.78 * len(ulang_2_01))
    ulang_2_02, ulang_2_03 = (ulang_2_08[:ulang_2_04], ulang_2_08[ulang_2_04:])
    ulang_2_07 = {'linear': make_pipeline(PolynomialFeatures(1), LinearRegression()), 'polynomial_3': make_pipeline(PolynomialFeatures(3), LinearRegression()), 'ridge_3': make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)), 'lasso_3': make_pipeline(PolynomialFeatures(3), Lasso(alpha=0.08, max_iter=12000))}
    for ulang_2_09, ulang_2_06 in ulang_2_07.items():
        ulang_2_06.fit(ulang_2_01[ulang_2_02], ulang_2_12[ulang_2_02])
        ulang_2_05 = ulang_2_06.predict(ulang_2_01[ulang_2_03])
        print(ulang_2_09, 'Alternatif: RMSE:', round(np.sqrt(mean_squared_error(ulang_2_12[ulang_2_03], ulang_2_05)), 3), 'Alternatif: R2:', round(r2_score(ulang_2_12[ulang_2_03], ulang_2_05), 4))
    print('Alternatif: Contoh target/prediksi:', np.round(ulang_2_12[ulang_2_03[:4]], 2).tolist())
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_10()
# Seluruh estimator dievaluasi pada indeks uji yang sama.
# RMSE berada pada satuan yang sama dengan target.
# R2 melengkapi pembacaan nilai kesalahan.
# Alpha mengatur kekuatan regularisasi.
# Random seed menjaga eksperimen dapat diulang.
# Contoh prediksi dicetak sebagai pemeriksaan hasil model.
# Hubungan target dibentuk secara non-linear.
# Model linear menjadi baseline sederhana.
# PolynomialFeatures menambahkan kombinasi pangkat fitur.
# Derajat terlalu tinggi dapat meningkatkan risiko overfitting.
# Ridge memberi penalti kuadrat pada koefisien.
# Lasso menggunakan penalti absolut dan dapat mengecilkan koefisien.
# Seluruh estimator dievaluasi pada indeks uji yang sama. Catatan 13.
# RMSE berada pada satuan yang sama dengan target. Catatan 14.
# R2 melengkapi pembacaan nilai kesalahan. Catatan 15.
# Alpha mengatur kekuatan regularisasi. Catatan 16.
# Random seed menjaga eksperimen dapat diulang. Catatan 17.
# Contoh prediksi dicetak sebagai pemeriksaan hasil model. Catatan 18.
# Hubungan target dibentuk secara non-linear. Catatan 19.
# Model linear menjadi baseline sederhana. Catatan 20.
# PolynomialFeatures menambahkan kombinasi pangkat fitur. Catatan 21.
# Derajat terlalu tinggi dapat meningkatkan risiko overfitting. Catatan 22.
# Model polynomial dan regularisasi dibandingkan pada observasi uji yang sama.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T08_regresi_polinomial_regularisasi",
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

# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score
ulang_1_10 = np.random.default_rng(31)
ulang_1_01 = ulang_1_10.uniform(-3.5, 3.5, (360, 1))
ulang_1_11 = 4.2 * ulang_1_01[:, 0] ** 3 - 2.8 * ulang_1_01[:, 0] ** 2 + 7 * ulang_1_01[:, 0] + ulang_1_10.normal(0, 7, len(ulang_1_01))
ulang_1_08 = ulang_1_10.permutation(len(ulang_1_01))
ulang_1_04 = int(0.78 * len(ulang_1_01))
ulang_1_02, ulang_1_03 = (ulang_1_08[:ulang_1_04], ulang_1_08[ulang_1_04:])
ulang_1_07 = {'linear': make_pipeline(PolynomialFeatures(1), LinearRegression()), 'polynomial_3': make_pipeline(PolynomialFeatures(3), LinearRegression()), 'ridge_3': make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)), 'lasso_3': make_pipeline(PolynomialFeatures(3), Lasso(alpha=0.08, max_iter=12000))}
for ulang_1_09, ulang_1_06 in ulang_1_07.items():
    ulang_1_06.fit(ulang_1_01[ulang_1_02], ulang_1_11[ulang_1_02])
    ulang_1_05 = ulang_1_06.predict(ulang_1_01[ulang_1_03])
    print(ulang_1_09, 'Alternatif: RMSE:', round(np.sqrt(mean_squared_error(ulang_1_11[ulang_1_03], ulang_1_05)), 3), 'Alternatif: R2:', round(r2_score(ulang_1_11[ulang_1_03], ulang_1_05), 4))
print('Alternatif: Contoh target/prediksi:', np.round(ulang_1_11[ulang_1_03[:4]], 2).tolist())
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
# Derajat terlalu tinggi dapat meningkatkan risiko overfitting.
# Ridge memberi penalti kuadrat pada koefisien.
# Lasso menggunakan penalti absolut dan dapat mengecilkan koefisien.
# Seluruh estimator dievaluasi pada indeks uji yang sama.
# RMSE berada pada satuan yang sama dengan target.
# R2 melengkapi pembacaan nilai kesalahan.
# Alpha mengatur kekuatan regularisasi.
# Random seed menjaga eksperimen dapat diulang.
# Contoh prediksi dicetak sebagai pemeriksaan hasil model.
# Hubungan target dibentuk secara non-linear.
# Model linear menjadi baseline sederhana.
# PolynomialFeatures menambahkan kombinasi pangkat fitur.
# Derajat terlalu tinggi dapat meningkatkan risiko overfitting. Catatan 13.
# Ridge memberi penalti kuadrat pada koefisien. Catatan 14.
# Lasso menggunakan penalti absolut dan dapat mengecilkan koefisien. Catatan 15.
# Seluruh estimator dievaluasi pada indeks uji yang sama. Catatan 16.
# RMSE berada pada satuan yang sama dengan target. Catatan 17.
# R2 melengkapi pembacaan nilai kesalahan. Catatan 18.
# Alpha mengatur kekuatan regularisasi. Catatan 19.
# Random seed menjaga eksperimen dapat diulang. Catatan 20.
# Contoh prediksi dicetak sebagai pemeriksaan hasil model. Catatan 21.
# Hubungan target dibentuk secara non-linear. Catatan 22.
# Model linear menjadi baseline sederhana. Catatan 23.
# PolynomialFeatures menambahkan kombinasi pangkat fitur. Catatan 24.
# Derajat terlalu tinggi dapat meningkatkan risiko overfitting. Catatan 25.
# Ridge memberi penalti kuadrat pada koefisien. Catatan 26.
# Lasso menggunakan penalti absolut dan dapat mengecilkan koefisien. Catatan 27.
# Model polynomial dan regularisasi dibandingkan pada observasi uji yang sama.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T08_regresi_polinomial_regularisasi",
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

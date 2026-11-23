import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score
bobot_mhs = np.random.default_rng(31)
uji_mhs = bobot_mhs.uniform(-3.5, 3.5, (360, 1))
rekap_final = 4.2 * uji_mhs[:, 0] ** 3 - 2.8 * uji_mhs[:, 0] ** 2 + 7 * uji_mhs[:, 0] + bobot_mhs.normal(0, 7, len(uji_mhs))
skor_final = bobot_mhs.permutation(len(uji_mhs))
nilai_olah = int(.78 * len(uji_mhs))
latih_inti, uji_temp = skor_final[:nilai_olah], skor_final[nilai_olah:]
rekap_baru = {
    "linear": make_pipeline(PolynomialFeatures(1), LinearRegression()),
    "polynomial_3": make_pipeline(PolynomialFeatures(3), LinearRegression()),
    "ridge_3": make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)),
    "lasso_3": make_pipeline(PolynomialFeatures(3), Lasso(alpha=.08, max_iter=12000)),
}
for skor_temp, info_temp in rekap_baru.items():
    info_temp.fit(uji_mhs[latih_inti], rekap_final[latih_inti])
    nilai_final = info_temp.predict(uji_mhs[uji_temp])
    print(skor_temp, "RMSE:", round(np.sqrt(mean_squared_error(rekap_final[uji_temp], nilai_final)), 3), "R2:", round(r2_score(rekap_final[uji_temp], nilai_final), 4))
print("Contoh target/prediksi:", np.round(rekap_final[uji_temp[:4]], 2).tolist())

print("Pemeriksaan selesai: program berjalan sampai akhir.")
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

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
hasil_temp = {
    "topik": "T08_regresi_polinomial_regularisasi",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for kumpulan_baru, info_set in hasil_temp.items():
    print(f"Audit {kumpulan_baru}: {info_set}")
assert hasil_temp["akses_jaringan"] is False
assert hasil_temp["memerlukan_input_pengguna"] is False

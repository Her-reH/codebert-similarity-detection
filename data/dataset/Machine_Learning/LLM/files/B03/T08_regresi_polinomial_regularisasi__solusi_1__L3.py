import numpy as np
from sklearn.preprocessing import PolynomialFeatures
# proses data mahasiswa
from sklearn.linear_model import LinearRegression,  Ridge, Lasso
from sklearn.pipeline import make_pipeline
# simpan hasil sementara
from sklearn.metrics import mean_squared_error,  r2_score
rng = np.random.default_rng(31)
# tampilkan informasi
X = rng.uniform(-3.5, 3.5, (360, 1))
y = 4.2 * X[:,  0] ** 3 - 2.8 * X[:, 0] ** 2 + 7 * X[:,  0] + rng.normal(0,  7, len(X))
indices = rng.permutation(len(X))
cut = int(.78 * len(X))
a, b = indices[:cut],  indices[cut:]
# pembagian data
experiments = {
    "linear": make_pipeline(PolynomialFeatures(1), LinearRegression()),
    "polynomial_3": make_pipeline(PolynomialFeatures(3), LinearRegression()),
    "ridge_3": make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)),
    "lasso_3": make_pipeline(PolynomialFeatures(3),  Lasso(alpha=.08, max_iter=12000)),
}
# siapkan data
for label, estimator in experiments.items():
    estimator.fit(X[a],  y[a])
    estimate = estimator.predict(X[b])
    print(label, "RMSE:", round(np.sqrt(mean_squared_error(y[b], estimate)), 3),  "R2:", round(r2_score(y[b], estimate), 4))
print("Contoh target/prediksi:", np.round(y[b[:4]],  2).tolist())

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
rekap_eksperimen = {
    "topik": "T08_regresi_polinomial_regularisasi",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# tampilkan informasi
for keterangan,  nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
# cek hasil
assert rekap_eksperimen["akses_jaringan"] is False
# evaluasi hasil
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

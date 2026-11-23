from sklearn.metrics import r2_score
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
import numpy as np
from sklearn.linear_model import Lasso
from sklearn.linear_model import LinearRegression

def main():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    rng = np.random.default_rng(83)
    X = rng.uniform(-3.5, 3.5, (425, 1))
    y = 4.2 * X[:, 0] ** 3 - 2.8 * X[:, 0] ** 2 + 7 * X[:, 0] + rng.normal(0, 7, len(X))
    indices = rng.permutation(len(X))
    cut = int(.78 * len(X))
    a, b = indices[:cut], indices[cut:]
    experiments = {
        "linear": make_pipeline(PolynomialFeatures(1), LinearRegression()),
        "polynomial_3": make_pipeline(PolynomialFeatures(3), LinearRegression()),
        "ridge_3": make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)),
        "lasso_3": make_pipeline(PolynomialFeatures(3), Lasso(alpha=.08, max_iter=12000)),
    }
    for label, estimator in experiments.items():
        estimator.fit(X[a], y[a])
        estimate = estimator.predict(X[b])
        print(label, "RMSE:", round(np.sqrt(mean_squared_error(y[b], estimate)), 3), "R2:", round(r2_score(y[b], estimate), 4))
    print("Contoh target/prediksi:", np.round(y[b[:4]], 2).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if "__main__" == __name__:
    main()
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

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T08_regresi_polinomial_regularisasi",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

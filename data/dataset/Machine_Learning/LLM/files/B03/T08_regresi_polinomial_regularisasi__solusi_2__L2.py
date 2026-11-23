import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score
def info_set():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    rekap_final = np.random.default_rng(83)
    uji_mhs = rekap_final.uniform(-3.5, 3.5, (425, 1))
    daftar_akhir = 4.2 * uji_mhs[:, 0] ** 3 - 2.8 * uji_mhs[:, 0] ** 2 + 7 * uji_mhs[:, 0] + rekap_final.normal(0, 7, len(uji_mhs))
    skor_final = rekap_final.permutation(len(uji_mhs))
    nilai_olah = int(.78 * len(uji_mhs))
    latih_inti, uji_temp = skor_final[:nilai_olah], skor_final[nilai_olah:]
    rekap_baru = {
        "linear": make_pipeline(PolynomialFeatures(1), LinearRegression()),
        "polynomial_3": make_pipeline(PolynomialFeatures(3), LinearRegression()),
        "ridge_3": make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)),
        "lasso_3": make_pipeline(PolynomialFeatures(3), Lasso(alpha=.08, max_iter=12000)),
    }
    for skor_temp, info_temp in rekap_baru.items():
        info_temp.fit(uji_mhs[latih_inti], daftar_akhir[latih_inti])
        nilai_final = info_temp.predict(uji_mhs[uji_temp])
        print(skor_temp, "RMSE:", round(np.sqrt(mean_squared_error(daftar_akhir[uji_temp], nilai_final)), 3), "R2:", round(r2_score(daftar_akhir[uji_temp], nilai_final), 4))
    print("Contoh target/prediksi:", np.round(daftar_akhir[uji_temp[:4]], 2).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    info_set()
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
bobot_mhs = {
    "topik": "T08_regresi_polinomial_regularisasi",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for kumpulan_baru, hasil_temp in bobot_mhs.items():
    print(f"Audit {kumpulan_baru}: {hasil_temp}")
assert bobot_mhs["akses_jaringan"] is False
assert bobot_mhs["memerlukan_input_pengguna"] is False

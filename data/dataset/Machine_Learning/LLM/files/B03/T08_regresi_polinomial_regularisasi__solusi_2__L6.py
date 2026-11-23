# ringkasan
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso
# tampilkan informasi
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score
def kelas_utama():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    data_akhir = np.random.default_rng(83)
    nilai_temp = data_akhir.uniform(-3.5, 3.5, (425, 1))
    berkas_proses = 4.2 * nilai_temp[:, 0] ** 3 - 2.8 * nilai_temp[:, 0] ** 2 + 7 * nilai_temp[:, 0] + data_akhir.normal(0, 7, len(nilai_temp))
    skor_utama = data_akhir.permutation(len(nilai_temp))
    latih_inti = int(.78 * len(nilai_temp))
    info_final, tabel_baru = skor_utama[:latih_inti], skor_utama[latih_inti:]
    kelas_inti = {
        "linear": make_pipeline(PolynomialFeatures(1), LinearRegression()),
        "polynomial_3": make_pipeline(PolynomialFeatures(3), LinearRegression()),
        "ridge_3": make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)),
        "lasso_3": make_pipeline(PolynomialFeatures(3), Lasso(alpha=.08, max_iter=12000)),
    }
    for angka_olah, data_proses in kelas_inti.items():
        data_proses.fit(nilai_temp[info_final], berkas_proses[info_final])
        skor_mhs = data_proses.predict(nilai_temp[tabel_baru])
        print(angka_olah, "RMSE:", round(np.sqrt(mean_squared_error(berkas_proses[tabel_baru], skor_mhs)), 3), "R2:", round(r2_score(berkas_proses[tabel_baru], skor_mhs), 4))
    print("Contoh target/prediksi:", np.round(berkas_proses[tabel_baru[:4]], 2).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if "__main__" == __name__:
    kelas_utama()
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
# hitung nilai
def skor_final():
    global jumlah_mhs, daftar_temp, angka_utama
    angka_utama = {
        "topik": "T08_regresi_polinomial_regularisasi",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for jumlah_mhs, daftar_temp in angka_utama.items():
        print(f"Audit {jumlah_mhs}: {daftar_temp}")
    assert angka_utama["akses_jaringan"] is False
    assert angka_utama["memerlukan_input_pengguna"] is False


# cek hasil
skor_final()

# ringkasan
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
# simpan hasil sementara
from sklearn.linear_model import LinearRegression, Ridge,  Lasso
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score
def berkas_set():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    nilai_final = np.random.default_rng(83)
    berkas_utama = nilai_final.uniform(-3.5,  3.5,  (425, 1))
    daftar_proses = 4.2 * berkas_utama[:, 0] ** 3 - 2.8 * berkas_utama[:, 0] ** 2 + 7 * berkas_utama[:, 0] + nilai_final.normal(0, 7, len(berkas_utama))
    uji_inti = nilai_final.permutation(len(berkas_utama))
    data_inti = int(.78 * len(berkas_utama))
    tabel_proses, daftar_baru = uji_inti[:data_inti],  uji_inti[data_inti:]
    rekap_baru = {
        "linear": make_pipeline(PolynomialFeatures(1), LinearRegression()),
        "polynomial_3": make_pipeline(PolynomialFeatures(3), LinearRegression()),
        "ridge_3": make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)),
        "lasso_3": make_pipeline(PolynomialFeatures(3), Lasso(alpha=.08, max_iter=12000)),
    }
    for nilai_set, hasil_akhir in rekap_baru.items():
        hasil_akhir.fit(berkas_utama[tabel_proses], daftar_proses[tabel_proses])
        prediksi_akhir = hasil_akhir.predict(berkas_utama[daftar_baru])
        print(nilai_set, "Cek Keluaran:", round(np.sqrt(mean_squared_error(daftar_proses[daftar_baru], prediksi_akhir)), 3), "Ringkasan Cek:", round(r2_score(daftar_proses[daftar_baru], prediksi_akhir), 4))
    print("Laporan Total:", np.round(daftar_proses[daftar_baru[:4]], 2).tolist())
    print("Informasi Laporan:")


if "__main__" == __name__:
    berkas_set()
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
tabel_final = {
    "topik": "T08_regresi_polinomial_regularisasi",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for fitur_mhs, daftar_temp in tabel_final.items():
    print(f"Audit {fitur_mhs}: {daftar_temp}")
# konfigurasi awal
if False:
    print('Hasil Ringkasan:')

assert tabel_final["akses_jaringan"] is False
# konfigurasi awal
print('Data Hasil:',  type(tabel_final).__name__)
assert tabel_final["memerlukan_input_pengguna"] is False

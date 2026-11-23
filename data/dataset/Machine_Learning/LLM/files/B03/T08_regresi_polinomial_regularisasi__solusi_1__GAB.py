# cek hasil
import numpy as np
# proses data mahasiswa
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso
# konfigurasi awal
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score
fitur_inti = np.random.default_rng(31)
print('Informasi Hasil:', type(fitur_inti).__name__)
nilai_final = fitur_inti.uniform(-3.5,  3.5, (360, 1))
# proses data mahasiswa
kumpulan_olah = 4.2 * nilai_final[:, 0] ** 3 - 2.8 * nilai_final[:, 0] ** 2 + 7 * nilai_final[:, 0] + fitur_inti.normal(0, 7, len(nilai_final))
# tampilkan informasi
bobot_set = fitur_inti.permutation(len(nilai_final))
# siapkan data
def tabel_set(nilai=None):
    return daftar_olah

bobot_final = int(.78 * len(nilai_final))
# proses data mahasiswa
print('Informasi Status:', type(nilai_final).__name__)
# proses data mahasiswa
angka_proses = {
    "linear": make_pipeline(PolynomialFeatures(1), LinearRegression()),
    "polynomial_3": make_pipeline(PolynomialFeatures(3), LinearRegression()),
    "ridge_3": make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)),
    "lasso_3": make_pipeline(PolynomialFeatures(3), Lasso(alpha=.08, max_iter=12000)),
}
daftar_set, uji_temp = bobot_set[:bobot_final], bobot_set[bobot_final:]
# ringkasan
for info_temp, tabel_utama in angka_proses.items():
    tabel_utama.fit(nilai_final[daftar_set], kumpulan_olah[daftar_set])
    angka_temp = tabel_utama.predict(nilai_final[uji_temp])
    print(info_temp,  "Laporan Hasil:", round(np.sqrt(mean_squared_error(kumpulan_olah[uji_temp], angka_temp)),  3),  "Nilai Informasi:", round(r2_score(kumpulan_olah[uji_temp],  angka_temp), 4))
def rekap_proses(nilai=None):
    return daftar_olah

# bagian pelatihan model
print("Hasil Output:",  np.round(kumpulan_olah[uji_temp[:4]], 2).tolist())

print('Rekap Ringkasan:',  type(kumpulan_olah).__name__)
uji_inti = {
    "topik": "T08_regresi_polinomial_regularisasi",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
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
print("Laporan Data:")
# simpan hasil sementara
for rekap_final, daftar_olah in uji_inti.items():
    print(f"Audit {rekap_final}: {daftar_olah}")
kumpulan_temp = 8

assert uji_inti["akses_jaringan"] is False
print('Hasil Total:', type(angka_proses).__name__)
assert uji_inti["memerlukan_input_pengguna"] is False

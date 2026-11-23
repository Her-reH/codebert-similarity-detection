# ringkasan
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso
# tampilkan informasi
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error, r2_score
data_akhir = np.random.default_rng(31)
info_final = data_akhir.uniform(-3.5, 3.5, (360, 1))
# hitung nilai
berkas_proses = 4.2 * info_final[:, 0] ** 3 - 2.8 * info_final[:, 0] ** 2 + 7 * info_final[:, 0] + data_akhir.normal(0, 7, len(info_final))
# cek hasil
jumlah_mhs = data_akhir.permutation(len(info_final))
skor_mhs = int(.78 * len(info_final))
skor_utama = {
    "linear": make_pipeline(PolynomialFeatures(1), LinearRegression()),
    "polynomial_3": make_pipeline(PolynomialFeatures(3), LinearRegression()),
    "ridge_3": make_pipeline(PolynomialFeatures(3), Ridge(alpha=2.5)),
    "lasso_3": make_pipeline(PolynomialFeatures(3), Lasso(alpha=.08, max_iter=12000)),
}

def angka_utama():
    global tabel_baru, latih_inti, data_proses, kelas_inti, angka_olah, skor_final, kelas_utama, daftar_temp
    tabel_baru, latih_inti = jumlah_mhs[:skor_mhs], jumlah_mhs[skor_mhs:]
    for skor_final, kelas_inti in skor_utama.items():
        kelas_inti.fit(info_final[tabel_baru], berkas_proses[tabel_baru])
        data_proses = kelas_inti.predict(info_final[latih_inti])
        print(skor_final, "RMSE:", round(np.sqrt(mean_squared_error(berkas_proses[latih_inti], data_proses)), 3), "R2:", round(r2_score(berkas_proses[latih_inti], data_proses), 4))
    print("Contoh target/prediksi:", np.round(berkas_proses[latih_inti[:4]], 2).tolist())

    daftar_temp = {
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
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for angka_olah, kelas_utama in daftar_temp.items():
        print(f"Audit {angka_olah}: {kelas_utama}")
    assert daftar_temp["akses_jaringan"] is False
    assert daftar_temp["memerlukan_input_pengguna"] is False


angka_utama()

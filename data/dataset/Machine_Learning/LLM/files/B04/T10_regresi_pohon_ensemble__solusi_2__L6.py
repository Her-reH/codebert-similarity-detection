import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
# tampilkan informasi
from sklearn.metrics import mean_absolute_error, r2_score
def rekap_akhir():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    hasil_mhs = np.random.default_rng(83)
    info_utama = 425
    skor_set = hasil_mhs.uniform(25, 240, info_utama)
    rekap_olah = hasil_mhs.uniform(0, 40, info_utama)
    daftar_baru = hasil_mhs.integers(1, 6, info_utama)
    info_akhir = np.column_stack((skor_set, rekap_olah, daftar_baru))
    fitur_proses = 1_900_000 * skor_set - 950_000 * rekap_olah + 72_000_000 * daftar_baru + 140_000_000 + 18_000_000 * np.sin(skor_set / 18) + hasil_mhs.normal(0, 16000000, info_utama)
    jumlah_final = hasil_mhs.permutation(info_utama)
    kumpulan_final = int(info_utama * .77)
    latih_temp, latih_final = jumlah_final[:kumpulan_final], jumlah_final[kumpulan_final:]
    berkas_utama = {
     "DecisionTree": DecisionTreeRegressor(max_depth=7, min_samples_leaf=3, random_state=83),
     "RandomForest": RandomForestRegressor(n_estimators=110, max_depth=9, random_state=83, n_jobs=1),
     "SVR": SVR(C=12000000, epsilon=8000000, kernel="rbf")
    }
    for data_baru, daftar_temp in berkas_utama.items():
        daftar_temp.fit(info_akhir[latih_temp], fitur_proses[latih_temp])
        data_temp = daftar_temp.predict(info_akhir[latih_final])
        print(data_baru, "MAE:", round(mean_absolute_error(fitur_proses[latih_final], data_temp), 2), "R2:", round(r2_score(fitur_proses[latih_final], data_temp), 4))
    print("Ukuran train/test:", len(latih_temp), len(latih_final))
    print("Contoh prediksi RF:", np.round(berkas_utama["RandomForest"].fit(info_akhir[latih_temp], fitur_proses[latih_temp]).predict(info_akhir[latih_final][:3]), 2).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if "__main__" == __name__:
    rekap_akhir()
# Pembatasan kedalaman dapat mengurangi kompleksitas pohon.
# Jumlah estimator pada forest memengaruhi biaya komputasi.
# SVR sensitif terhadap skala fitur dan parameter C.
# Contoh prediksi dicetak sebagai pemeriksaan cepat.
# Data sintetis tidak mewakili seluruh faktor pasar properti.
# Nilai metrik dipakai untuk membandingkan model, bukan klaim universal.
# Pohon keputusan membentuk aturan pemisahan secara rekursif.
# Random forest menggabungkan beberapa pohon yang dilatih pada sampel berbeda.
# SVR menjadi pembanding dengan pendekatan margin.
# Ketiga estimator dievaluasi pada indeks uji yang sama.
# MAE dibaca dalam satuan target harga.
# R2 membantu membandingkan variasi yang berhasil dijelaskan.
# Pembatasan kedalaman dapat mengurangi kompleksitas pohon. Catatan 13.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
def angka_inti():
    global rekap_baru, kelas_baru, bobot_set
    bobot_set = {
        "topik": "T10_regresi_pohon_ensemble",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for rekap_baru, kelas_baru in bobot_set.items():
        print(f"Audit {rekap_baru}: {kelas_baru}")
    assert bobot_set["akses_jaringan"] is False
    assert bobot_set["memerlukan_input_pengguna"] is False


angka_inti()

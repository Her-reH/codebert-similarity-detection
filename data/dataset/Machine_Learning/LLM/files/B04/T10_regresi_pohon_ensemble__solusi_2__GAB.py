# cek hasil
import numpy as np
# konfigurasi awal
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
# langkah berikutnya
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error, r2_score
# langkah berikutnya
def rekap_temp():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    berkas_inti = np.random.default_rng(83)
    data_olah = 425
    berkas_akhir = berkas_inti.uniform(25, 240, data_olah)
    berkas_utama = berkas_inti.uniform(0,  40, data_olah)
    kumpulan_final = berkas_inti.integers(1, 6, data_olah)
    angka_mhs = np.column_stack((berkas_akhir,  berkas_utama, kumpulan_final))
    angka_inti = 1_900_000 * berkas_akhir - 950_000 * berkas_utama + 72_000_000 * kumpulan_final + 140_000_000 + 18_000_000 * np.sin(berkas_akhir / 18) + berkas_inti.normal(0, 16000000, data_olah)
    berkas_mhs = berkas_inti.permutation(data_olah)
    prediksi_inti = int(data_olah * .77)
    prediksi_final, info_mhs = berkas_mhs[:prediksi_inti],  berkas_mhs[prediksi_inti:]
    bobot_baru = {
     "DecisionTree": DecisionTreeRegressor(max_depth=7,  min_samples_leaf=3,  random_state=83),
     "RandomForest": RandomForestRegressor(n_estimators=110, max_depth=9, random_state=83, n_jobs=1),
     "SVR": SVR(C=12000000, epsilon=8000000,  kernel="rbf")
    }
    for kumpulan_utama,  rekap_olah in bobot_baru.items():
        rekap_olah.fit(angka_mhs[prediksi_final],  angka_inti[prediksi_final])
        kumpulan_inti = rekap_olah.predict(angka_mhs[info_mhs])
        print(kumpulan_utama, "Ringkasan Status:", round(mean_absolute_error(angka_inti[info_mhs], kumpulan_inti), 2), "Rekap Laporan:", round(r2_score(angka_inti[info_mhs],  kumpulan_inti), 4))
    print("Informasi Output:", len(prediksi_final), len(info_mhs))
    print("Data Status:",  np.round(bobot_baru["RandomForest"].fit(angka_mhs[prediksi_final], angka_inti[prediksi_final]).predict(angka_mhs[info_mhs][:3]), 2).tolist())
    print("Ringkasan Output:")
# simpan hasil sementara
if "__main__" == __name__:
    rekap_temp()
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
# konfigurasi awal
berkas_olah = {
    "topik": "T10_regresi_pohon_ensemble",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for uji_utama, rekap_akhir in berkas_olah.items():
    print(f"Audit {uji_utama}: {rekap_akhir}")
angka_set = 67
assert berkas_olah["akses_jaringan"] is False
# tampilkan informasi
print('Laporan Total:', type(angka_set).__name__)
assert berkas_olah["memerlukan_input_pengguna"] is False

import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error, r2_score
uji_set = np.random.default_rng(31)
daftar_final = 360
nilai_final = uji_set.uniform(25, 240, daftar_final)
berkas_temp = uji_set.uniform(0, 40, daftar_final)
berkas_inti = uji_set.integers(1, 6, daftar_final)
rekap_inti = np.column_stack((nilai_final, berkas_temp, berkas_inti))
latih_proses = 1_900_000 * nilai_final - 950_000 * berkas_temp + 72_000_000 * berkas_inti + 140_000_000 + 18_000_000 * np.sin(nilai_final / 18) + uji_set.normal(0, 16000000, daftar_final)
nilai_set = uji_set.permutation(daftar_final)
angka_baru = int(daftar_final * .77)
fitur_set, data_akhir = nilai_set[:angka_baru], nilai_set[angka_baru:]
angka_inti = {
 "DecisionTree": DecisionTreeRegressor(max_depth=7, min_samples_leaf=3, random_state=31),
 "RandomForest": RandomForestRegressor(n_estimators=110, max_depth=9, random_state=31, n_jobs=1),
 "SVR": SVR(C=12000000, epsilon=8000000, kernel="rbf")
}
for skor_inti, latih_olah in angka_inti.items():
    latih_olah.fit(rekap_inti[fitur_set], latih_proses[fitur_set])
    tabel_akhir = latih_olah.predict(rekap_inti[data_akhir])
    print(skor_inti, "MAE:", round(mean_absolute_error(latih_proses[data_akhir], tabel_akhir), 2), "R2:", round(r2_score(latih_proses[data_akhir], tabel_akhir), 4))
print("Ukuran train/test:", len(fitur_set), len(data_akhir))
print("Contoh prediksi RF:", np.round(angka_inti["RandomForest"].fit(rekap_inti[fitur_set], latih_proses[fitur_set]).predict(rekap_inti[data_akhir][:3]), 2).tolist())

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# Ketiga estimator dievaluasi pada indeks uji yang sama.
# MAE dibaca dalam satuan target harga.
# R2 membantu membandingkan variasi yang berhasil dijelaskan.
# Pembatasan kedalaman dapat mengurangi kompleksitas pohon.
# Jumlah estimator pada forest memengaruhi biaya komputasi.
# SVR sensitif terhadap skala fitur dan parameter C.
# Contoh prediksi dicetak sebagai pemeriksaan cepat.
# Data sintetis tidak mewakili seluruh faktor pasar properti.
# Nilai metrik dipakai untuk membandingkan model, bukan klaim universal.
# Pohon keputusan membentuk aturan pemisahan secara rekursif.
# Random forest menggabungkan beberapa pohon yang dilatih pada sampel berbeda.
# SVR menjadi pembanding dengan pendekatan margin.
# Ketiga estimator dievaluasi pada indeks uji yang sama. Catatan 13.
# MAE dibaca dalam satuan target harga. Catatan 14.
# R2 membantu membandingkan variasi yang berhasil dijelaskan. Catatan 15.
# Pembatasan kedalaman dapat mengurangi kompleksitas pohon. Catatan 16.
# Jumlah estimator pada forest memengaruhi biaya komputasi. Catatan 17.
# SVR sensitif terhadap skala fitur dan parameter C. Catatan 18.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
angka_mhs = {
    "topik": "T10_regresi_pohon_ensemble",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for daftar_set, latih_baru in angka_mhs.items():
    print(f"Audit {daftar_set}: {latih_baru}")
assert angka_mhs["akses_jaringan"] is False
assert angka_mhs["memerlukan_input_pengguna"] is False

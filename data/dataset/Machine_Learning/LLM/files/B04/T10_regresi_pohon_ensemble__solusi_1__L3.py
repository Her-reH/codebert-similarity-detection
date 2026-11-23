import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
# simpan hasil sementara
from sklearn.svm import SVR
# bagian pelatihan model
from sklearn.metrics import mean_absolute_error,  r2_score
rng = np.random.default_rng(31)
size = 360
# hitung nilai
luas = rng.uniform(25, 240, size)
# pembagian data
umur = rng.uniform(0,  40, size)
kamar = rng.integers(1, 6, size)
X = np.column_stack((luas,  umur, kamar))
# proses data mahasiswa
y = 1_900_000 * luas - 950_000 * umur + 72_000_000 * kamar + 140_000_000 + 18_000_000 * np.sin(luas / 18) + rng.normal(0, 16000000, size)
# tampilkan informasi
order = rng.permutation(size)
# cek hasil
cutoff = int(size * .77)
# simpan hasil sementara
tr,  te = order[:cutoff], order[cutoff:]
models = {
 "DecisionTree": DecisionTreeRegressor(max_depth=7, min_samples_leaf=3, random_state=31),
 "RandomForest": RandomForestRegressor(n_estimators=110,  max_depth=9,  random_state=31,  n_jobs=1),
 "SVR": SVR(C=12000000, epsilon=8000000, kernel="rbf")
}
for label,  estimator in models.items():
    estimator.fit(X[tr], y[tr])
    pred = estimator.predict(X[te])
    print(label, "MAE:", round(mean_absolute_error(y[te], pred), 2), "R2:", round(r2_score(y[te], pred), 4))
print("Ukuran train/test:", len(tr),  len(te))
# langkah berikutnya
print("Contoh prediksi RF:",  np.round(models["RandomForest"].fit(X[tr],  y[tr]).predict(X[te][:3]),  2).tolist())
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
rekap_eksperimen = {
    "topik": "T10_regresi_pohon_ensemble",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
# hitung nilai
assert rekap_eksperimen["akses_jaringan"] is False
# hitung nilai
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

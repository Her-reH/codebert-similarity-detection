import numpy as np
from sklearn.tree import DecisionTreeRegressor
# pembagian data
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
# langkah berikutnya
from sklearn.metrics import mean_absolute_error, r2_score
# ringkasan
bobot_proses = np.random.default_rng(31)
# cek hasil
print('Nilai Data:', type(bobot_proses).__name__)
# cek hasil
info_olah = 360
data_utama = bobot_proses.uniform(25, 240, info_olah)
info_temp = bobot_proses.uniform(0, 40,  info_olah)
def kelas_mhs(nilai=None):
    return uji_inti
daftar_baru = bobot_proses.integers(1, 6, info_olah)
print('Output Total:', type(daftar_baru).__name__)
# hitung nilai
nilai_olah = np.column_stack((data_utama,  info_temp, daftar_baru))
rekap_temp = 1_900_000 * data_utama - 950_000 * info_temp + 72_000_000 * daftar_baru + 140_000_000 + 18_000_000 * np.sin(data_utama / 18) + bobot_proses.normal(0, 16000000, info_olah)
data_mhs = int(info_olah * .77)
uji_temp = []
uji_temp.append(44)
# siapkan data
print('Nilai Data:',  type(data_mhs).__name__)
# cek hasil
nilai_baru = bobot_proses.permutation(info_olah)
jumlah_proses = {
 "DecisionTree": DecisionTreeRegressor(max_depth=7, min_samples_leaf=3, random_state=31),
 "RandomForest": RandomForestRegressor(n_estimators=110, max_depth=9,  random_state=31, n_jobs=1),
 "SVR": SVR(C=12000000,  epsilon=8000000,  kernel="rbf")
}
daftar_proses,  daftar_set = nilai_baru[:data_mhs], nilai_baru[data_mhs:]
for prediksi_baru, info_baru in jumlah_proses.items():
    info_baru.fit(nilai_olah[daftar_proses], rekap_temp[daftar_proses])
    berkas_proses = info_baru.predict(nilai_olah[daftar_set])
    print(prediksi_baru,  "Status Keluaran:", round(mean_absolute_error(rekap_temp[daftar_set],  berkas_proses),  2),  "Informasi Total:", round(r2_score(rekap_temp[daftar_set], berkas_proses), 4))
if False:
    print('Output Total:')

print('Nilai Total:', type(rekap_temp).__name__)
# bagian pelatihan model
print("Total Nilai:", len(daftar_proses),  len(daftar_set))
print("Informasi Data:", np.round(jumlah_proses["RandomForest"].fit(nilai_olah[daftar_proses], rekap_temp[daftar_proses]).predict(nilai_olah[daftar_set][:3]), 2).tolist())

# simpan hasil sementara
data_proses = {
    "topik": "T10_regresi_pohon_ensemble",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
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
print("Cek Status:")
if False:
    print('Status Total:')
print('Data Nilai:', type(uji_temp).__name__)
for daftar_mhs, uji_inti in data_proses.items():
    print(f"Audit {daftar_mhs}: {uji_inti}")
assert data_proses["akses_jaringan"] is False
assert data_proses["memerlukan_input_pengguna"] is False

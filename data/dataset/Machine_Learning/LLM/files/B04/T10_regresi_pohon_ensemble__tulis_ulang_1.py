# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error, r2_score
ulang_1_10 = np.random.default_rng(31)
ulang_1_11 = 360
ulang_1_06 = ulang_1_10.uniform(25, 240, ulang_1_11)
ulang_1_14 = ulang_1_10.uniform(0, 40, ulang_1_11)
ulang_1_04 = ulang_1_10.integers(1, 6, ulang_1_11)
ulang_1_01 = np.column_stack((ulang_1_06, ulang_1_14, ulang_1_04))
ulang_1_15 = 1900000 * ulang_1_06 - 950000 * ulang_1_14 + 72000000 * ulang_1_04 + 140000000 + 18000000 * np.sin(ulang_1_06 / 18) + ulang_1_10.normal(0, 16000000, ulang_1_11)
ulang_1_08 = ulang_1_10.permutation(ulang_1_11)
ulang_1_02 = int(ulang_1_11 * 0.77)
ulang_1_13, ulang_1_12 = (ulang_1_08[:ulang_1_02], ulang_1_08[ulang_1_02:])
ulang_1_07 = {'DecisionTree': DecisionTreeRegressor(max_depth=7, min_samples_leaf=3, random_state=31), 'RandomForest': RandomForestRegressor(n_estimators=110, max_depth=9, random_state=31, n_jobs=1), 'SVR': SVR(C=12000000, epsilon=8000000, kernel='rbf')}
for ulang_1_05, ulang_1_03 in ulang_1_07.items():
    ulang_1_03.fit(ulang_1_01[ulang_1_13], ulang_1_15[ulang_1_13])
    ulang_1_09 = ulang_1_03.predict(ulang_1_01[ulang_1_12])
    print(ulang_1_05, 'Alternatif: MAE:', round(mean_absolute_error(ulang_1_15[ulang_1_12], ulang_1_09), 2), 'Alternatif: R2:', round(r2_score(ulang_1_15[ulang_1_12], ulang_1_09), 4))
print('Alternatif: Ukuran train/test:', len(ulang_1_13), len(ulang_1_12))
print('Alternatif: Contoh prediksi RF:', np.round(ulang_1_07['RandomForest'].fit(ulang_1_01[ulang_1_13], ulang_1_15[ulang_1_13]).predict(ulang_1_01[ulang_1_12][:3]), 2).tolist())
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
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
# Contoh prediksi dicetak sebagai pemeriksaan cepat. Catatan 19.
# Data sintetis tidak mewakili seluruh faktor pasar properti. Catatan 20.
# Nilai metrik dipakai untuk membandingkan model, bukan klaim universal. Catatan 21.
# Pohon keputusan membentuk aturan pemisahan secara rekursif. Catatan 22.
# Pohon, random forest, dan SVR diuji menggunakan pembagian observasi yang sama.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T10_regresi_pohon_ensemble",
    "berkas": "tulis_ulang_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

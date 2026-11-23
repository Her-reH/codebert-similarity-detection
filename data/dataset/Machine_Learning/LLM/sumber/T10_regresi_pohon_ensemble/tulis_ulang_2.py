# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error, r2_score

def ulang_2_07():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_11 = np.random.default_rng(83)
    ulang_2_12 = 425
    ulang_2_06 = ulang_2_11.uniform(25, 240, ulang_2_12)
    ulang_2_15 = ulang_2_11.uniform(0, 40, ulang_2_12)
    ulang_2_04 = ulang_2_11.integers(1, 6, ulang_2_12)
    ulang_2_01 = np.column_stack((ulang_2_06, ulang_2_15, ulang_2_04))
    ulang_2_16 = 1900000 * ulang_2_06 - 950000 * ulang_2_15 + 72000000 * ulang_2_04 + 140000000 + 18000000 * np.sin(ulang_2_06 / 18) + ulang_2_11.normal(0, 16000000, ulang_2_12)
    ulang_2_09 = ulang_2_11.permutation(ulang_2_12)
    ulang_2_02 = int(ulang_2_12 * 0.77)
    ulang_2_14, ulang_2_13 = (ulang_2_09[:ulang_2_02], ulang_2_09[ulang_2_02:])
    ulang_2_08 = {'DecisionTree': DecisionTreeRegressor(max_depth=7, min_samples_leaf=3, random_state=83), 'RandomForest': RandomForestRegressor(n_estimators=110, max_depth=9, random_state=83, n_jobs=1), 'SVR': SVR(C=12000000, epsilon=8000000, kernel='rbf')}
    for ulang_2_05, ulang_2_03 in ulang_2_08.items():
        ulang_2_03.fit(ulang_2_01[ulang_2_14], ulang_2_16[ulang_2_14])
        ulang_2_10 = ulang_2_03.predict(ulang_2_01[ulang_2_13])
        print(ulang_2_05, 'Alternatif: MAE:', round(mean_absolute_error(ulang_2_16[ulang_2_13], ulang_2_10), 2), 'Alternatif: R2:', round(r2_score(ulang_2_16[ulang_2_13], ulang_2_10), 4))
    print('Alternatif: Ukuran train/test:', len(ulang_2_14), len(ulang_2_13))
    print('Alternatif: Contoh prediksi RF:', np.round(ulang_2_08['RandomForest'].fit(ulang_2_01[ulang_2_14], ulang_2_16[ulang_2_14]).predict(ulang_2_01[ulang_2_13][:3]), 2).tolist())
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_07()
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
# Jumlah estimator pada forest memengaruhi biaya komputasi. Catatan 14.
# SVR sensitif terhadap skala fitur dan parameter C. Catatan 15.
# Contoh prediksi dicetak sebagai pemeriksaan cepat. Catatan 16.
# Data sintetis tidak mewakili seluruh faktor pasar properti. Catatan 17.
# Pohon, random forest, dan SVR diuji menggunakan pembagian observasi yang sama.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T10_regresi_pohon_ensemble",
    "berkas": "tulis_ulang_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

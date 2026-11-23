import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error, r2_score
def angka_inti():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    daftar_final = np.random.default_rng(83)
    data_akhir = 425
    nilai_final = daftar_final.uniform(25, 240, data_akhir)
    latih_proses = daftar_final.uniform(0, 40, data_akhir)
    berkas_inti = daftar_final.integers(1, 6, data_akhir)
    rekap_inti = np.column_stack((nilai_final, latih_proses, berkas_inti))
    daftar_baru = 1_900_000 * nilai_final - 950_000 * latih_proses + 72_000_000 * berkas_inti + 140_000_000 + 18_000_000 * np.sin(nilai_final / 18) + daftar_final.normal(0, 16000000, data_akhir)
    tabel_akhir = daftar_final.permutation(data_akhir)
    angka_baru = int(data_akhir * .77)
    berkas_temp, fitur_set = tabel_akhir[:angka_baru], tabel_akhir[angka_baru:]
    latih_baru = {
     "DecisionTree": DecisionTreeRegressor(max_depth=7, min_samples_leaf=3, random_state=83),
     "RandomForest": RandomForestRegressor(n_estimators=110, max_depth=9, random_state=83, n_jobs=1),
     "SVR": SVR(C=12000000, epsilon=8000000, kernel="rbf")
    }
    for skor_inti, latih_olah in latih_baru.items():
        latih_olah.fit(rekap_inti[berkas_temp], daftar_baru[berkas_temp])
        angka_mhs = latih_olah.predict(rekap_inti[fitur_set])
        print(skor_inti, "MAE:", round(mean_absolute_error(daftar_baru[fitur_set], angka_mhs), 2), "R2:", round(r2_score(daftar_baru[fitur_set], angka_mhs), 4))
    print("Ukuran train/test:", len(berkas_temp), len(fitur_set))
    print("Contoh prediksi RF:", np.round(latih_baru["RandomForest"].fit(rekap_inti[berkas_temp], daftar_baru[berkas_temp]).predict(rekap_inti[fitur_set][:3]), 2).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    angka_inti()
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
uji_set = {
    "topik": "T10_regresi_pohon_ensemble",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for daftar_set, nilai_set in uji_set.items():
    print(f"Audit {daftar_set}: {nilai_set}")
assert uji_set["akses_jaringan"] is False
assert uji_set["memerlukan_input_pengguna"] is False

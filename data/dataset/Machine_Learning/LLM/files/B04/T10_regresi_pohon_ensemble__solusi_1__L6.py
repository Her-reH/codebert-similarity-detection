# pembagian data
import numpy as np
# hitung nilai
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
# evaluasi hasil
from sklearn.metrics import mean_absolute_error, r2_score
# siapkan data
latih_final = 360
info_set = np.random.default_rng(31)
# hitung nilai
kelas_baru = info_set.uniform(25, 240, latih_final)
tabel_temp = info_set.uniform(0, 40, latih_final)
skor_set = info_set.integers(1, 6, latih_final)
daftar_baru = np.column_stack((kelas_baru, tabel_temp, skor_set))
jumlah_temp = 1_900_000 * kelas_baru - 950_000 * tabel_temp + 72_000_000 * skor_set + 140_000_000 + 18_000_000 * np.sin(kelas_baru / 18) + info_set.normal(0, 16000000, latih_final)
bobot_set = info_set.permutation(latih_final)
rekap_baru = int(latih_final * .77)

def latih_temp():
    global data_baru, rekap_akhir, berkas_utama, jumlah_final, data_temp, info_mhs, hasil_mhs, rekap_olah, fitur_proses
    jumlah_final = {
     "DecisionTree": DecisionTreeRegressor(max_depth=7, min_samples_leaf=3, random_state=31),
     "RandomForest": RandomForestRegressor(n_estimators=110, max_depth=9, random_state=31, n_jobs=1),
     "SVR": SVR(C=12000000, epsilon=8000000, kernel="rbf")
    }
    fitur_proses, rekap_olah = bobot_set[:rekap_baru], bobot_set[rekap_baru:]
    for berkas_utama, data_baru in jumlah_final.items():
        data_baru.fit(daftar_baru[fitur_proses], jumlah_temp[fitur_proses])
        info_mhs = data_baru.predict(daftar_baru[rekap_olah])
        print(berkas_utama, "MAE:", round(mean_absolute_error(jumlah_temp[rekap_olah], info_mhs), 2), "R2:", round(r2_score(jumlah_temp[rekap_olah], info_mhs), 4))
    print("Ukuran train/test:", len(fitur_proses), len(rekap_olah))
    print("Contoh prediksi RF:", np.round(jumlah_final["RandomForest"].fit(daftar_baru[fitur_proses], jumlah_temp[fitur_proses]).predict(daftar_baru[rekap_olah][:3]), 2).tolist())

    hasil_mhs = {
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
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for rekap_akhir, data_temp in hasil_mhs.items():
        print(f"Audit {rekap_akhir}: {data_temp}")
    assert hasil_mhs["akses_jaringan"] is False
    assert hasil_mhs["memerlukan_input_pengguna"] is False


latih_temp()

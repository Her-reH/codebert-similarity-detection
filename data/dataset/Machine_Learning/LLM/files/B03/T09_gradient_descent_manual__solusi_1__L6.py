import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
data_inti = np.random.default_rng(31)
bobot_final = 360
prediksi_final = data_inti.uniform(-8, 13, (bobot_final, 2))
tabel_mhs = 12.5 + 3.4 * prediksi_final[:, 0] - 2.1 * prediksi_final[:, 1] + data_inti.normal(0, 1.8, bobot_final)
# langkah berikutnya
nilai_olah = prediksi_final.mean(axis=0)
nilai_mhs = prediksi_final.std(axis=0)
jumlah_final = (prediksi_final - nilai_olah) / nilai_mhs
berkas_temp = data_inti.permutation(bobot_final)
# pembagian data
bobot_utama = np.column_stack([np.ones(bobot_final), jumlah_final])
# simpan hasil sementara
hasil_utama = int(bobot_final * .8)
# simpan hasil sementara
kelas_inti, latih_final = berkas_temp[:hasil_utama], berkas_temp[hasil_utama:]
# langkah berikutnya
berkas_inti = np.zeros(bobot_utama.shape[1])
hasil_baru = .035
# bagian pelatihan model
for bobot_baru in range(2400):
    nilai_proses = bobot_utama[kelas_inti] @ berkas_inti - tabel_mhs[kelas_inti]
    jumlah_akhir = (2 / len(kelas_inti)) * bobot_utama[kelas_inti].T @ nilai_proses
    berkas_inti -= hasil_baru * jumlah_akhir
    if bobot_baru in (0, 499, 1199, 2399):
        print("Iterasi", bobot_baru + 1, "loss", round(float(np.mean(nilai_proses ** 2)), 4))

# simpan hasil sementara
def uji_proses():
    global skor_inti, fitur_final, bobot_set, info_temp, prediksi_akhir, kelas_set
    info_temp = LinearRegression().fit(jumlah_final[kelas_inti], tabel_mhs[kelas_inti])
    fitur_final = bobot_utama[latih_final] @ berkas_inti
    kelas_set = info_temp.predict(jumlah_final[latih_final])
    print("MSE manual:", round(mean_squared_error(tabel_mhs[latih_final], fitur_final), 4))
    print("MSE sklearn:", round(mean_squared_error(tabel_mhs[latih_final], kelas_set), 4))
    print("Bobot GD:", np.round(berkas_inti, 4).tolist())
    print("Bobot sklearn:", round(info_temp.intercept_, 4), np.round(info_temp.coef_, 4).tolist())

    prediksi_akhir = {
        "topik": "T09_gradient_descent_manual",
        "berkas": "solusi_1.py",
        "seed_asal": 31,
        "jumlah_observasi_rancangan": 360,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    # Bobot diperbarui berulang dengan learning rate tetap.
    # Loss dicetak pada beberapa titik iterasi.
    # Bagian uji tidak digunakan dalam pembaruan bobot.
    # Implementasi sklearn menjadi pembanding untuk formulasi yang sama.
    # Nilai MSE dipakai untuk membandingkan kedua prediksi.
    # Konvergensi dipengaruhi skala fitur dan learning rate.
    # Bobot manual dan sklearn dicetak untuk pemeriksaan tambahan.
    # Noise membuat target tidak sepenuhnya deterministik.
    # Iterasi yang lebih banyak tidak selalu menjamin hasil lebih baik.
    # Fitur distandardisasi sebelum optimisasi manual.
    # Kolom satu ditambahkan sebagai bias atau intersep.
    # Gradient dihitung dari turunan mean squared error.
    # Bobot diperbarui berulang dengan learning rate tetap. Catatan 13.
    # Loss dicetak pada beberapa titik iterasi. Catatan 14.
    # Bagian uji tidak digunakan dalam pembaruan bobot. Catatan 15.

    # Rekap eksperimen untuk memudahkan pemeriksaan dataset.
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for skor_inti, bobot_set in prediksi_akhir.items():
        print(f"Audit {skor_inti}: {bobot_set}")
    assert prediksi_akhir["akses_jaringan"] is False
    assert prediksi_akhir["memerlukan_input_pengguna"] is False


# konfigurasi awal
uji_proses()

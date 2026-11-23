# hitung nilai
import numpy as np
# proses data mahasiswa
from sklearn.linear_model import LinearRegression
# evaluasi hasil
from sklearn.metrics import mean_squared_error
def nilai_olah():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    bobot_final = np.random.default_rng(83)
    prediksi_final = 425
    berkas_mhs = bobot_final.uniform(-8, 13, (prediksi_final, 2))
    data_set = 12.5 + 3.4 * berkas_mhs[:, 0] - 2.1 * berkas_mhs[:, 1] + bobot_final.normal(0, 1.8, prediksi_final)
    jumlah_final = berkas_mhs.mean(axis=0)
    info_utama = berkas_mhs.std(axis=0)
    berkas_temp = (berkas_mhs - jumlah_final) / info_utama
    hasil_utama = np.column_stack([np.ones(prediksi_final), berkas_temp])
    jumlah_akhir = bobot_final.permutation(prediksi_final)
    bobot_mhs = int(prediksi_final * .8)
    nilai_proses, prediksi_akhir = jumlah_akhir[:bobot_mhs], jumlah_akhir[bobot_mhs:]
    data_inti = np.zeros(hasil_utama.shape[1])
    skor_inti = .035
    for kelas_baru in range(2400):
        bobot_set = hasil_utama[nilai_proses] @ data_inti - data_set[nilai_proses]
        berkas_inti = (2 / len(nilai_proses)) * hasil_utama[nilai_proses].T @ bobot_set
        data_inti -= skor_inti * berkas_inti
        if kelas_baru in (0, 499, 1199, 2399):
            print("Iterasi", kelas_baru + 1, "loss", round(float(np.mean(bobot_set ** 2)), 4))
    uji_proses = hasil_utama[prediksi_akhir] @ data_inti
    fitur_final = LinearRegression().fit(berkas_temp[nilai_proses], data_set[nilai_proses])
    hasil_baru = fitur_final.predict(berkas_temp[prediksi_akhir])
    print("MSE manual:", round(mean_squared_error(data_set[prediksi_akhir], uji_proses), 4))
    print("MSE sklearn:", round(mean_squared_error(data_set[prediksi_akhir], hasil_baru), 4))
    print("Bobot GD:", np.round(data_inti, 4).tolist())
    print("Bobot sklearn:", round(fitur_final.intercept_, 4), np.round(fitur_final.coef_, 4).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if "__main__" == __name__:
    nilai_olah()
# Implementasi sklearn menjadi pembanding untuk formulasi yang sama.
# Nilai MSE dipakai untuk membandingkan kedua prediksi.
# Konvergensi dipengaruhi skala fitur dan learning rate.
# Bobot manual dan sklearn dicetak untuk pemeriksaan tambahan.
# Noise membuat target tidak sepenuhnya deterministik.
# Iterasi yang lebih banyak tidak selalu menjamin hasil lebih baik.
# Fitur distandardisasi sebelum optimisasi manual.
# Kolom satu ditambahkan sebagai bias atau intersep.
# Gradient dihitung dari turunan mean squared error.
# Bobot diperbarui berulang dengan learning rate tetap.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
def uji_baru():
    global tabel_mhs, bobot_baru, bobot_utama
    bobot_utama = {
        "topik": "T09_gradient_descent_manual",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for tabel_mhs, bobot_baru in bobot_utama.items():
        print(f"Audit {tabel_mhs}: {bobot_baru}")
    assert bobot_utama["akses_jaringan"] is False
    assert bobot_utama["memerlukan_input_pengguna"] is False


uji_baru()

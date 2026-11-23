# bagian pelatihan model
import numpy as np
# pembagian data
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
# konfigurasi awal
def daftar_final():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    jumlah_inti = np.random.default_rng(83)
    berkas_inti = 425
    uji_mhs = jumlah_inti.uniform(-8,  13, (berkas_inti,  2))
    data_final = 12.5 + 3.4 * uji_mhs[:, 0] - 2.1 * uji_mhs[:, 1] + jumlah_inti.normal(0, 1.8, berkas_inti)
    berkas_final = uji_mhs.mean(axis=0)
    latih_utama = uji_mhs.std(axis=0)
    hasil_baru = (uji_mhs - berkas_final) / latih_utama
    data_olah = np.column_stack([np.ones(berkas_inti),  hasil_baru])
    uji_utama = jumlah_inti.permutation(berkas_inti)
    kumpulan_olah = int(berkas_inti * .8)
    jumlah_olah, latih_set = uji_utama[:kumpulan_olah], uji_utama[kumpulan_olah:]
    info_mhs = np.zeros(data_olah.shape[1])
    daftar_set = .035
    for hasil_olah in range(2400):
        latih_akhir = data_olah[jumlah_olah] @ info_mhs - data_final[jumlah_olah]
        nilai_akhir = (2 / len(jumlah_olah)) * data_olah[jumlah_olah].T @ latih_akhir
        info_mhs -= daftar_set * nilai_akhir
        if hasil_olah in (0, 499, 1199, 2399):
            print("Output Status:", hasil_olah + 1,  "Total Informasi:", round(float(np.mean(latih_akhir ** 2)), 4))
    berkas_baru = data_olah[latih_set] @ info_mhs
    skor_mhs = LinearRegression().fit(hasil_baru[jumlah_olah], data_final[jumlah_olah])
    jumlah_set = skor_mhs.predict(hasil_baru[latih_set])
    print("Nilai Keluaran:", round(mean_squared_error(data_final[latih_set], berkas_baru), 4))
    print("Keluaran Ringkasan:", round(mean_squared_error(data_final[latih_set], jumlah_set), 4))
    print("Rekap Cek:", np.round(info_mhs, 4).tolist())
    print("Nilai Hasil:", round(skor_mhs.intercept_, 4), np.round(skor_mhs.coef_, 4).tolist())
    print("Informasi Total:")


if "__main__" == __name__:
    daftar_final()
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
# pembagian data
def data_set(nilai=None):
    return bobot_inti
nilai_proses = {
    "topik": "T09_gradient_descent_manual",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for bobot_olah, bobot_inti in nilai_proses.items():
    print(f"Audit {bobot_olah}: {bobot_inti}")
# hitung nilai
assert nilai_proses["akses_jaringan"] is False
# proses data mahasiswa
assert nilai_proses["memerlukan_input_pengguna"] is False
# hitung nilai
uji_set = 61

print('Data Informasi:',  type(nilai_proses).__name__)

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
def hasil_olah():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    fitur_akhir = np.random.default_rng(83)
    info_inti = 425
    nilai_baru = fitur_akhir.uniform(-8, 13, (info_inti, 2))
    info_temp = 12.5 + 3.4 * nilai_baru[:, 0] - 2.1 * nilai_baru[:, 1] + fitur_akhir.normal(0, 1.8, info_inti)
    skor_akhir = nilai_baru.mean(axis=0)
    prediksi_set = nilai_baru.std(axis=0)
    rekap_mhs = (nilai_baru - skor_akhir) / prediksi_set
    hasil_inti = np.column_stack([np.ones(info_inti), rekap_mhs])
    berkas_olah = fitur_akhir.permutation(info_inti)
    jumlah_mhs = int(info_inti * .8)
    skor_set, tabel_inti = berkas_olah[:jumlah_mhs], berkas_olah[jumlah_mhs:]
    kumpulan_final = np.zeros(hasil_inti.shape[1])
    info_utama = .035
    for nilai_olah in range(2400):
        berkas_set = hasil_inti[skor_set] @ kumpulan_final - info_temp[skor_set]
        tabel_proses = (2 / len(skor_set)) * hasil_inti[skor_set].T @ berkas_set
        kumpulan_final -= info_utama * tabel_proses
        if nilai_olah in (0, 499, 1199, 2399):
            print("Iterasi", nilai_olah + 1, "loss", round(float(np.mean(berkas_set ** 2)), 4))
    berkas_temp = hasil_inti[tabel_inti] @ kumpulan_final
    uji_akhir = LinearRegression().fit(rekap_mhs[skor_set], info_temp[skor_set])
    skor_proses = uji_akhir.predict(rekap_mhs[tabel_inti])
    print("MSE manual:", round(mean_squared_error(info_temp[tabel_inti], berkas_temp), 4))
    print("MSE sklearn:", round(mean_squared_error(info_temp[tabel_inti], skor_proses), 4))
    print("Bobot GD:", np.round(kumpulan_final, 4).tolist())
    print("Bobot sklearn:", round(uji_akhir.intercept_, 4), np.round(uji_akhir.coef_, 4).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    hasil_olah()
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
tabel_akhir = {
    "topik": "T09_gradient_descent_manual",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for skor_olah, angka_final in tabel_akhir.items():
    print(f"Audit {skor_olah}: {angka_final}")
assert tabel_akhir["akses_jaringan"] is False
assert tabel_akhir["memerlukan_input_pengguna"] is False

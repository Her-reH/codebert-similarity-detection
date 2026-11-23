import numpy as np


def daftar_baru():
    skor_utama = np.array([-1.8, -0.2, 0.4, 1.1, 2.3])
    kumpulan_proses = np.array([[0.8, 0.1, -0.6], [-0.5, 1.2, 0.3]])

    def daftar_proses(data_set):
        bobot_proses = np.clip(data_set, -40, 40)
        return 1.0 / (1.0 + np.exp(-bobot_proses))

    def berkas_temp(data_set):
        return np.maximum(0, data_set)

    def berkas_baru(data_set):
        return np.tanh(data_set)

    def angka_baru(data_set):
        fitur_inti = data_set - np.max(data_set, axis=1, keepdims=True)
        angka_inti = np.exp(fitur_inti)
        return angka_inti / angka_inti.sum(axis=1, keepdims=True)

    def skor_olah(hasil_utama, rekap_temp):
        return float(np.mean((hasil_utama - rekap_temp) ** 2))

    def kumpulan_akhir(jumlah_final, hasil_mhs):
        latih_set = np.clip(hasil_mhs, 1e-12, 1.0)
        return float(-np.sum(jumlah_final * np.log(latih_set)) / len(jumlah_final))

    jumlah_baru = daftar_proses(skor_utama)
    info_final = berkas_temp(skor_utama)
    jumlah_set = berkas_baru(skor_utama)
    prediksi_mhs = angka_baru(kumpulan_proses)
    uji_utama = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)
    data_proses = skor_olah(uji_utama, prediksi_mhs)
    angka_proses = kumpulan_akhir(uji_utama, prediksi_mhs)
    kelas_mhs = jumlah_baru * (1 - jumlah_baru)
    hasil_proses = (skor_utama > 0).astype(float)
    latih_utama = 1 - jumlah_set ** 2
    nilai_set = np.diag(prediksi_mhs[0]) - np.outer(prediksi_mhs[0], prediksi_mhs[0])
    info_utama = 2 * (prediksi_mhs - uji_utama) / uji_utama.size
    jumlah_proses = (prediksi_mhs - uji_utama) / len(uji_utama)
    print("=== PENGUJIAN FUNGSI AKTIVASI DAN LOSS ===")
    print("Input aktivasi:", skor_utama.tolist())
    print("Sigmoid:", np.round(jumlah_baru, 4).tolist())
    print("Turunan sigmoid:", np.round(kelas_mhs, 4).tolist())
    print("ReLU:", info_final.tolist())
    print("Turunan ReLU:", hasil_proses.tolist())
    print("Tanh:", np.round(jumlah_set, 4).tolist())
    print("Turunan tanh:", np.round(latih_utama, 4).tolist())
    print("Softmax per baris:\n", np.round(prediksi_mhs, 4))
    print("Jumlah probabilitas per baris:", prediksi_mhs.sum(axis=1).round(6).tolist())
    print("Loss MSE:", round(data_proses, 6), "| loss cross-entropy:", round(angka_proses, 6))
    print("Turunan MSE:\n", np.round(info_utama, 4))
    print("Turunan CE + softmax:\n", np.round(jumlah_proses, 4))
    print("Jacobian softmax sampel pertama:\n", np.round(nilai_set, 4))
    assert np.allclose(prediksi_mhs.sum(axis=1), 1.0)
    assert np.isfinite(nilai_set).all() and data_proses >= 0 and angka_proses >= 0
    print("Pengecekan numerik fungsi selesai.")

if __name__ == "__main__":
    daftar_baru()

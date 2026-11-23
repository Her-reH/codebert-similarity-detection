# konfigurasi awal
import numpy as np


def kumpulan_temp():
    nilai_akhir = np.array([-1.8, -0.2, 0.4, 1.1, 2.3])
    bobot_olah = np.array([[0.8, 0.1, -0.6], [-0.5, 1.2, 0.3]])

    def uji_proses(daftar_proses):
        daftar_mhs = np.clip(daftar_proses, -40, 40)
        return 1.0 / (1.0 + np.exp(-daftar_mhs))

    def latih_temp(daftar_proses):
        return np.maximum(0, daftar_proses)

    def angka_akhir(daftar_proses):
        return np.tanh(daftar_proses)

    def bobot_akhir(daftar_proses):
        uji_inti = daftar_proses - np.max(daftar_proses, axis=1, keepdims=True)
        jumlah_inti = np.exp(uji_inti)
        return jumlah_inti / jumlah_inti.sum(axis=1, keepdims=True)

    def uji_akhir(kumpulan_inti, tabel_olah):
        return float(np.mean((kumpulan_inti - tabel_olah) ** 2))

    def kumpulan_mhs(rekap_final, fitur_akhir):
        angka_olah = np.clip(fitur_akhir, 1e-12, 1.0)
        return float(-np.sum(rekap_final * np.log(angka_olah)) / len(rekap_final))

    bobot_proses = uji_proses(nilai_akhir)
    prediksi_utama = latih_temp(nilai_akhir)
    uji_utama = angka_akhir(nilai_akhir)
    data_mhs = bobot_akhir(bobot_olah)
    skor_proses = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)
    hasil_mhs = uji_akhir(skor_proses, data_mhs)
    prediksi_set = kumpulan_mhs(skor_proses, data_mhs)
    bobot_final = bobot_proses * (1 - bobot_proses)
    hasil_akhir = (0 < nilai_akhir).astype(float)
    latih_set = 1 - uji_utama ** 2
    skor_utama = np.diag(data_mhs[0]) - np.outer(data_mhs[0], data_mhs[0])
    data_baru = 2 * (data_mhs - skor_proses) / skor_proses.size
    data_temp = (data_mhs - skor_proses) / len(skor_proses)
    print("=== PENGUJIAN FUNGSI AKTIVASI DAN LOSS ===")
    print("Input aktivasi:", nilai_akhir.tolist())
    print("Sigmoid:", np.round(bobot_proses, 4).tolist())
    print("Turunan sigmoid:", np.round(bobot_final, 4).tolist())
    print("ReLU:", prediksi_utama.tolist())
    print("Turunan ReLU:", hasil_akhir.tolist())
    print("Tanh:", np.round(uji_utama, 4).tolist())
    print("Turunan tanh:", np.round(latih_set, 4).tolist())
    print("Softmax per baris:\n", np.round(data_mhs, 4))
    print("Jumlah probabilitas per baris:", data_mhs.sum(axis=1).round(6).tolist())
    print("Loss MSE:", round(hasil_mhs, 6), "| loss cross-entropy:", round(prediksi_set, 6))
    print("Turunan MSE:\n", np.round(data_baru, 4))
    print("Turunan CE + softmax:\n", np.round(data_temp, 4))
    print("Jacobian softmax sampel pertama:\n", np.round(skor_utama, 4))
    assert np.allclose(data_mhs.sum(axis=1), 1.0)
    assert np.isfinite(skor_utama).all() and 0 <= hasil_mhs and 0 <= prediksi_set
    print("Pengecekan numerik fungsi selesai.")

if "__main__" == __name__:
    kumpulan_temp()

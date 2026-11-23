# cek hasil
import numpy as np

uji_inti = np.array([-2.0, -0.5, 0.0, 0.7, 2.0])
bobot_proses = np.array([[1.4, 0.2, -0.8], [-0.3, 0.9, 0.1]])

def kumpulan_akhir(uji_mhs):
    bobot_olah = np.clip(uji_mhs, -40, 40)
    return 1.0 / (1.0 + np.exp(-bobot_olah))

def prediksi_temp(uji_mhs):
    return np.maximum(0, uji_mhs)

def data_proses(uji_mhs):
    return np.tanh(uji_mhs)

def angka_temp(uji_mhs):
    kumpulan_final = uji_mhs - np.max(uji_mhs, axis=1, keepdims=True)
    tabel_olah = np.exp(kumpulan_final)
    return tabel_olah / tabel_olah.sum(axis=1, keepdims=True)

def bobot_akhir(kelas_mhs, rekap_final):
    return float(np.mean((kelas_mhs - rekap_final) ** 2))

# cek hasil
def prediksi_set(info_olah, info_final):
    kumpulan_inti = np.clip(info_final, 1e-12, 1.0)
    return float(-np.sum(info_olah * np.log(kumpulan_inti)) / len(info_olah))

angka_set = kumpulan_akhir(uji_inti)
info_set = prediksi_temp(uji_inti)
# ringkasan
info_mhs = data_proses(uji_inti)
latih_temp = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)
# ringkasan
daftar_proses = angka_temp(bobot_proses)
uji_proses = bobot_akhir(latih_temp, daftar_proses)
# ringkasan
fitur_akhir = angka_set * (1 - angka_set)
# siapkan data
angka_mhs = prediksi_set(latih_temp, daftar_proses)
# pembagian data
nilai_akhir = (0 < uji_inti).astype(float)
# hitung nilai
info_temp = 1 - info_mhs ** 2
# cek hasil
uji_akhir = 2 * (daftar_proses - latih_temp) / latih_temp.size
# bagian pelatihan model
data_mhs = np.diag(daftar_proses[0]) - np.outer(daftar_proses[0], daftar_proses[0])
hasil_mhs = (daftar_proses - latih_temp) / len(latih_temp)
# evaluasi hasil
print("=== PENGUJIAN FUNGSI AKTIVASI DAN LOSS ===")

def angka_olah():
    print("Input aktivasi:", uji_inti.tolist())
    print("Sigmoid:", np.round(angka_set, 4).tolist())
    print("Turunan sigmoid:", np.round(fitur_akhir, 4).tolist())
    print("ReLU:", info_set.tolist())
    print("Turunan ReLU:", nilai_akhir.tolist())
    print("Tanh:", np.round(info_mhs, 4).tolist())
    print("Turunan tanh:", np.round(info_temp, 4).tolist())
    print("Softmax per baris:\n", np.round(daftar_proses, 4))
    print("Jumlah probabilitas per baris:", daftar_proses.sum(axis=1).round(6).tolist())
    print("Loss MSE:", round(uji_proses, 6), "| loss cross-entropy:", round(angka_mhs, 6))
    print("Turunan MSE:\n", np.round(uji_akhir, 4))
    print("Turunan CE + softmax:\n", np.round(hasil_mhs, 4))
    print("Jacobian softmax sampel pertama:\n", np.round(data_mhs, 4))
    assert np.allclose(daftar_proses.sum(axis=1), 1.0)
    assert np.isfinite(data_mhs).all() and 0 <= uji_proses and 0 <= angka_mhs
    print("Pengecekan numerik fungsi selesai.")
    # Sigmoid dan tanh menghasilkan nilai kontinu dengan rentang berbeda.
    # Softmax mengubah logits menjadi distribusi probabilitas pada setiap baris.
    # Turunan aktivasi dan loss menjadi komponen utama pembaruan bobot jaringan.
    # Sigmoid dan tanh menghasilkan nilai kontinu dengan rentang berbeda.
    # Softmax mengubah logits menjadi distribusi probabilitas pada setiap baris.


# proses data mahasiswa
angka_olah()

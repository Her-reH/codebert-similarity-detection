import numpy as np

skor_olah = np.array([-2.0, -0.5, 0.0, 0.7, 2.0])
uji_utama = np.array([[1.4, 0.2, -0.8], [-0.3, 0.9, 0.1]])

def jumlah_baru(jumlah_final):
    bobot_proses = np.clip(jumlah_final, -40, 40)
    return 1.0 / (1.0 + np.exp(-bobot_proses))

def prediksi_mhs(jumlah_final):
    return np.maximum(0, jumlah_final)

def fitur_inti(jumlah_final):
    return np.tanh(jumlah_final)

def daftar_proses(jumlah_final):
    angka_baru = jumlah_final - np.max(jumlah_final, axis=1, keepdims=True)
    angka_inti = np.exp(angka_baru)
    return angka_inti / angka_inti.sum(axis=1, keepdims=True)

def data_proses(berkas_baru, latih_set):
    return float(np.mean((berkas_baru - latih_set) ** 2))

def kumpulan_akhir(hasil_utama, skor_utama):
    hasil_mhs = np.clip(skor_utama, 1e-12, 1.0)
    return float(-np.sum(hasil_utama * np.log(hasil_mhs)) / len(hasil_utama))

berkas_temp = jumlah_baru(skor_olah)
info_final = prediksi_mhs(skor_olah)
jumlah_set = fitur_inti(skor_olah)
rekap_temp = daftar_proses(uji_utama)
daftar_baru = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)
angka_proses = data_proses(daftar_baru, rekap_temp)
kumpulan_proses = kumpulan_akhir(daftar_baru, rekap_temp)
kelas_mhs = berkas_temp * (1 - berkas_temp)
hasil_proses = (skor_olah > 0).astype(float)
latih_utama = 1 - jumlah_set ** 2
nilai_set = np.diag(rekap_temp[0]) - np.outer(rekap_temp[0], rekap_temp[0])
info_utama = 2 * (rekap_temp - daftar_baru) / daftar_baru.size
jumlah_proses = (rekap_temp - daftar_baru) / len(daftar_baru)
print("=== PENGUJIAN FUNGSI AKTIVASI DAN LOSS ===")
print("Input aktivasi:", skor_olah.tolist())
print("Sigmoid:", np.round(berkas_temp, 4).tolist())
print("Turunan sigmoid:", np.round(kelas_mhs, 4).tolist())
print("ReLU:", info_final.tolist())
print("Turunan ReLU:", hasil_proses.tolist())
print("Tanh:", np.round(jumlah_set, 4).tolist())
print("Turunan tanh:", np.round(latih_utama, 4).tolist())
print("Softmax per baris:\n", np.round(rekap_temp, 4))
print("Jumlah probabilitas per baris:", rekap_temp.sum(axis=1).round(6).tolist())
print("Loss MSE:", round(angka_proses, 6), "| loss cross-entropy:", round(kumpulan_proses, 6))
print("Turunan MSE:\n", np.round(info_utama, 4))
print("Turunan CE + softmax:\n", np.round(jumlah_proses, 4))
print("Jacobian softmax sampel pertama:\n", np.round(nilai_set, 4))
assert np.allclose(rekap_temp.sum(axis=1), 1.0)
assert np.isfinite(nilai_set).all() and angka_proses >= 0 and kumpulan_proses >= 0
print("Pengecekan numerik fungsi selesai.")
# Sigmoid dan tanh menghasilkan nilai kontinu dengan rentang berbeda.
# Softmax mengubah logits menjadi distribusi probabilitas pada setiap baris.
# Turunan aktivasi dan loss menjadi komponen utama pembaruan bobot jaringan.
# Sigmoid dan tanh menghasilkan nilai kontinu dengan rentang berbeda.
# Softmax mengubah logits menjadi distribusi probabilitas pada setiap baris.

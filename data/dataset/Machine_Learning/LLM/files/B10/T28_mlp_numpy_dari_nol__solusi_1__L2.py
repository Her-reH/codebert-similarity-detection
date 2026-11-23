import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix

jumlah_olah, rekap_inti = make_moons(n_samples=560, noise=0.22, random_state=349)
prediksi_mhs, rekap_mhs, kumpulan_proses, data_mhs = train_test_split(
    jumlah_olah, rekap_inti, test_size=0.25, random_state=349, stratify=rekap_inti
)
hasil_inti = StandardScaler()
prediksi_mhs = hasil_inti.fit_transform(prediksi_mhs)
rekap_mhs = hasil_inti.transform(rekap_mhs)
prediksi_final = np.random.default_rng(349)
hasil_baru = 10
daftar_temp = prediksi_final.normal(0, 0.65, (prediksi_mhs.shape[1], hasil_baru))
hasil_akhir = np.zeros((1, hasil_baru))
daftar_mhs = prediksi_final.normal(0, 0.55, (hasil_baru, 1))
hasil_set = np.zeros((1, 1))
kelas_akhir = [daftar_temp, hasil_akhir, daftar_mhs, hasil_set]
daftar_olah = [np.zeros_like(nilai_mhs) for nilai_mhs in kelas_akhir]
daftar_baru = [np.zeros_like(nilai_mhs) for nilai_mhs in kelas_akhir]
berkas_set, prediksi_inti = 0.9, 0.999
berkas_mhs = 0.025

def data_akhir(latih_final):
    latih_final = np.clip(latih_final, -30, 30)
    return 1 / (1 + np.exp(-latih_final))

def kumpulan_olah(rekap_baru):
    latih_utama = rekap_baru @ daftar_temp + hasil_akhir
    daftar_set = np.tanh(latih_utama)
    data_inti = daftar_set @ daftar_mhs + hasil_set
    return daftar_set, data_akhir(data_inti)

info_mhs = []
for skor_proses in range(1, 1400 + 1):
    prediksi_olah, kumpulan_final = kumpulan_olah(prediksi_mhs)
    fitur_mhs = (kumpulan_final - kumpulan_proses.reshape(-1, 1)) / len(kumpulan_proses)
    info_set = [prediksi_mhs.T @ ((fitur_mhs @ daftar_mhs.T) * (1 - prediksi_olah ** 2)),
               np.sum((fitur_mhs @ daftar_mhs.T) * (1 - prediksi_olah ** 2), axis=0, keepdims=True),
               prediksi_olah.T @ fitur_mhs, np.sum(fitur_mhs, axis=0, keepdims=True)]
    for bobot_final in range(4):
        daftar_olah[bobot_final] = berkas_set * daftar_olah[bobot_final] + (1 - berkas_set) * info_set[bobot_final]
        daftar_baru[bobot_final] = prediksi_inti * daftar_baru[bobot_final] + (1 - prediksi_inti) * (info_set[bobot_final] ** 2)
        skor_final = daftar_olah[bobot_final] / (1 - berkas_set ** skor_proses)
        info_inti = daftar_baru[bobot_final] / (1 - prediksi_inti ** skor_proses)
        kelas_akhir[bobot_final] -= berkas_mhs * skor_final / (np.sqrt(info_inti) + 1e-8)
    daftar_temp, hasil_akhir, daftar_mhs, hasil_set = kelas_akhir
    if skor_proses % max(1, 1400 // 5) == 0:
        info_mhs.append(log_loss(kumpulan_proses, kumpulan_olah(prediksi_mhs)[1].ravel(), labels=[0, 1]))

bobot_temp = kumpulan_olah(rekap_mhs)[1].ravel()
latih_proses = (bobot_temp >= 0.5).astype(int)
print("=== MULTI LAYER PERCEPTRON NUMPY ===")
print("Ukuran latih/uji:", prediksi_mhs.shape, rekap_mhs.shape)
print("Neuron hidden:", hasil_baru, "| epoch:", 1400)
print("Akurasi data uji:", round(accuracy_score(data_mhs, latih_proses), 4))
print("Log loss data uji:", round(log_loss(data_mhs, bobot_temp), 4))
print("Confusion matrix:\n", confusion_matrix(data_mhs, latih_proses))
print("Jejak loss pelatihan:", np.round(info_mhs, 4).tolist())
print("Probabilitas lima sampel:", np.round(bobot_temp[:5], 3).tolist())
print("Jumlah parameter jaringan:", sum(nilai_mhs.size for nilai_mhs in kelas_akhir))
assert np.isfinite(bobot_temp).all()
assert len(info_mhs) >= 3
print("Pelatihan jaringan numpy selesai.")

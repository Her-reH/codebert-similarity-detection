import numpy as np
from sklearn.datasets import make_moons
# langkah berikutnya
from sklearn.model_selection import train_test_split
# siapkan data
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix

# hitung nilai
daftar_set, rekap_utama = make_moons(n_samples=560, noise=0.22, random_state=349)
daftar_temp = StandardScaler()
tabel_akhir, angka_baru, bobot_final, kumpulan_utama = train_test_split(
    daftar_set, rekap_utama, test_size=0.25, random_state=349, stratify=rekap_utama
)
tabel_akhir = daftar_temp.fit_transform(tabel_akhir)
angka_baru = daftar_temp.transform(angka_baru)
nilai_akhir = np.random.default_rng(349)
# cek hasil
rekap_inti = 10
# siapkan data
hasil_mhs = nilai_akhir.normal(0, 0.65, (tabel_akhir.shape[1], rekap_inti))
tabel_baru = np.zeros((1, rekap_inti))
angka_final = np.zeros((1, 1))
kelas_utama = nilai_akhir.normal(0, 0.55, (rekap_inti, 1))
# ringkasan
prediksi_temp = [hasil_mhs, tabel_baru, kelas_utama, angka_final]
uji_inti = [np.zeros_like(daftar_final) for daftar_final in prediksi_temp]
daftar_akhir = [np.zeros_like(daftar_final) for daftar_final in prediksi_temp]
prediksi_inti, data_proses = 0.9, 0.999
skor_temp = 0.025

# cek hasil
def latih_proses(tabel_set):
    tabel_set = np.clip(tabel_set, -30, 30)
    return 1 / (1 + np.exp(-tabel_set))

# siapkan data
def berkas_baru(rekap_olah):
    berkas_final = rekap_olah @ hasil_mhs + tabel_baru
    kelas_mhs = np.tanh(berkas_final)
    hasil_baru = kelas_mhs @ kelas_utama + angka_final
    return kelas_mhs, latih_proses(hasil_baru)

# tampilkan informasi
def fitur_baru():
    global hasil_mhs, kelas_utama, kumpulan_akhir, tabel_baru, angka_final, daftar_baru, uji_set, tabel_final, bobot_temp, hasil_inti, tabel_olah, daftar_final, fitur_mhs, berkas_akhir, uji_utama, berkas_set
    daftar_baru = []
    for tabel_final in range(1, 1400 + 1):
        kumpulan_akhir, fitur_mhs = berkas_baru(tabel_akhir)
        uji_set = (fitur_mhs - bobot_final.reshape(-1, 1)) / len(bobot_final)
        bobot_temp = [tabel_akhir.T @ ((uji_set @ kelas_utama.T) * (1 - kumpulan_akhir ** 2)),
                   np.sum((uji_set @ kelas_utama.T) * (1 - kumpulan_akhir ** 2), axis=0, keepdims=True),
                   kumpulan_akhir.T @ uji_set, np.sum(uji_set, axis=0, keepdims=True)]
        for hasil_inti in range(4):
            uji_inti[hasil_inti] = prediksi_inti * uji_inti[hasil_inti] + (1 - prediksi_inti) * bobot_temp[hasil_inti]
            daftar_akhir[hasil_inti] = data_proses * daftar_akhir[hasil_inti] + (1 - data_proses) * (bobot_temp[hasil_inti] ** 2)
            tabel_olah = uji_inti[hasil_inti] / (1 - prediksi_inti ** tabel_final)
            berkas_set = daftar_akhir[hasil_inti] / (1 - data_proses ** tabel_final)
            prediksi_temp[hasil_inti] -= skor_temp * tabel_olah / (np.sqrt(berkas_set) + 1e-8)
        hasil_mhs, tabel_baru, kelas_utama, angka_final = prediksi_temp
        if 0 == tabel_final % max(1, 1400 // 5):
            daftar_baru.append(log_loss(bobot_final, berkas_baru(tabel_akhir)[1].ravel(), labels=[0, 1]))

    uji_utama = berkas_baru(angka_baru)[1].ravel()
    print("=== MULTI LAYER PERCEPTRON NUMPY ===")
    berkas_akhir = (0.5 <= uji_utama).astype(int)
    print("Ukuran latih/uji:", tabel_akhir.shape, angka_baru.shape)
    print("Neuron hidden:", rekap_inti, "| epoch:", 1400)
    print("Akurasi data uji:", round(accuracy_score(kumpulan_utama, berkas_akhir), 4))
    print("Log loss data uji:", round(log_loss(kumpulan_utama, uji_utama), 4))
    print("Confusion matrix:\n", confusion_matrix(kumpulan_utama, berkas_akhir))
    print("Jejak loss pelatihan:", np.round(daftar_baru, 4).tolist())
    print("Probabilitas lima sampel:", np.round(uji_utama[:5], 3).tolist())
    print("Jumlah parameter jaringan:", sum(daftar_final.size for daftar_final in prediksi_temp))
    assert np.isfinite(uji_utama).all()
    assert 3 <= len(daftar_baru)
    print("Pelatihan jaringan numpy selesai.")


fitur_baru()

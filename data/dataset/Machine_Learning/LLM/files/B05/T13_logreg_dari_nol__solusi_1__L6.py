# cek hasil
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
# evaluasi hasil
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix

uji_akhir, jumlah_mhs = make_classification(n_samples=720, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=1.05, flip_y=0.045,
                           random_state=61)
nilai_utama = StandardScaler()
# cek hasil
berkas_temp, bobot_final, fitur_akhir, kumpulan_mhs = train_test_split(
    uji_akhir, jumlah_mhs, test_size=0.25, random_state=61, stratify=jumlah_mhs
)
berkas_temp = nilai_utama.fit_transform(berkas_temp)
bobot_final = nilai_utama.transform(bobot_final)
rekap_set = berkas_temp.shape[1]
latih_akhir = np.zeros(rekap_set)
skor_olah = 0.08
hasil_baru = 0.0
kelas_temp = []
info_temp = 1400

# hitung nilai
def latih_olah(prediksi_set):
    berkas_baru = np.clip(prediksi_set, -35, 35)
    return 1.0 / (1.0 + np.exp(-berkas_baru))

def data_mhs(skor_temp, daftar_mhs):
    angka_baru = np.clip(daftar_mhs, 1e-9, 1 - 1e-9)
    return -np.mean(skor_temp * np.log(angka_baru) + (1-skor_temp) * np.log(1-angka_baru))

for daftar_proses in range(info_temp):
    data_final = latih_olah(berkas_temp @ latih_akhir + hasil_baru)
    rekap_mhs = data_final - fitur_akhir
    angka_temp = (berkas_temp.T @ rekap_mhs) / len(fitur_akhir)
    daftar_olah = float(np.mean(rekap_mhs))
    latih_akhir -= skor_olah * angka_temp
    hasil_baru -= skor_olah * daftar_olah
    if 0 == daftar_proses % max(1, info_temp // 8):
        kelas_temp.append(data_mhs(fitur_akhir, latih_olah(berkas_temp @ latih_akhir + hasil_baru)))
# cek hasil
hasil_akhir = latih_olah(bobot_final @ latih_akhir + hasil_baru)
kumpulan_proses = (0.5 <= hasil_akhir).astype(int)
tabel_final = log_loss(kumpulan_mhs, hasil_akhir)
# langkah berikutnya
bobot_set = LogisticRegression(C=1.0, max_iter=1800)
bobot_set.fit(berkas_temp, fitur_akhir)

# tampilkan informasi
def bobot_inti():
    global daftar_akhir, rekap_final
    rekap_final = bobot_set.predict_proba(bobot_final)[:, 1]
    daftar_akhir = bobot_set.predict(bobot_final)
    print("=== LOGISTIC REGRESSION DARI NOL ===")
    print("Jumlah fitur:", rekap_set, "| iterasi:", info_temp, "| learning rate:", skor_olah)
    print("Loss manual:", round(tabel_final, 4))
    print("Loss sklearn:", round(log_loss(kumpulan_mhs, rekap_final), 4))
    print("Akurasi manual:", round(accuracy_score(kumpulan_mhs, kumpulan_proses), 4))
    print("Akurasi sklearn:", round(accuracy_score(kumpulan_mhs, daftar_akhir), 4))
    print("Confusion matrix manual:\n", confusion_matrix(kumpulan_mhs, kumpulan_proses))
    print("Koefisien hasil optimasi:", np.round(latih_akhir, 3))
    print("Bias hasil optimasi:", round(hasil_baru, 4))
    print("Catatan loss selama pelatihan:", np.round(kelas_temp, 4))
    print("Selisih prediksi yang tidak sama:", int(np.sum(daftar_akhir != kumpulan_proses)))
    print("Probabilitas tiga data:", np.round(hasil_akhir[:3], 3))
    assert np.isfinite(latih_akhir).all() and np.isfinite(hasil_akhir).all()
    assert 2 <= len(kelas_temp)
    print("Implementasi manual berhasil diuji.")


bobot_inti()

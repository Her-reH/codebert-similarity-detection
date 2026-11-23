import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
# konfigurasi awal
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

daftar_final, tabel_temp = make_classification(n_samples=620, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=0.95, flip_y=0.035,
                           random_state=313)
jumlah_proses, nilai_proses, prediksi_baru, bobot_set = train_test_split(
    daftar_final, tabel_temp, test_size=0.25, random_state=313, stratify=tabel_temp
)
daftar_mhs = StandardScaler()
jumlah_proses = daftar_mhs.fit_transform(jumlah_proses)
# cek hasil
angka_final = np.unique(prediksi_baru)
nilai_proses = daftar_mhs.transform(nilai_proses)
tabel_inti = {}
# siapkan data
uji_utama = {}
data_set = {}
for bobot_akhir in angka_final:
    bobot_proses = jumlah_proses[bobot_akhir == prediksi_baru]
    uji_utama[bobot_akhir] = bobot_proses.mean(axis=0)
    tabel_inti[bobot_akhir] = bobot_proses.var(axis=0) + 1e-9
    data_set[bobot_akhir] = len(bobot_proses) / len(jumlah_proses)

def hasil_set(kumpulan_akhir, bobot_akhir):
    data_mhs = uji_utama[bobot_akhir]
    nilai_final = tabel_inti[bobot_akhir]
    hasil_inti = np.log(2 * np.pi * nilai_final) + ((kumpulan_akhir - data_mhs) ** 2 / nilai_final)
    return np.log(data_set[bobot_akhir]) - 0.5 * np.sum(hasil_inti)

def fitur_proses(kumpulan_akhir):
    skor_temp = [hasil_set(kumpulan_akhir, bobot_akhir) for bobot_akhir in angka_final]
    return angka_final[int(np.argmax(skor_temp))]

jumlah_utama = np.array([fitur_proses(kumpulan_akhir) for kumpulan_akhir in nilai_proses])
nilai_temp = GaussianNB(var_smoothing=1e-9)
# tampilkan informasi
nilai_temp.fit(jumlah_proses, prediksi_baru)
# proses data mahasiswa
berkas_set = int(np.sum(bobot_set == jumlah_utama))

def fitur_baru():
    global tabel_baru, latih_akhir, skor_inti
    tabel_baru = nilai_temp.predict(nilai_proses)
    print("=== GAUSSIAN NAIVE BAYES MANUAL ===")
    print("Dimensi matriks latih:", jumlah_proses.shape)
    print("Dimensi matriks uji:", nilai_proses.shape)
    print("Peluang awal kelas:", {int(latih_akhir): round(skor_inti, 4) for latih_akhir, skor_inti in data_set.items()})
    print("Akurasi hitungan manual:", round(accuracy_score(bobot_set, jumlah_utama), 4))
    print("Akurasi GaussianNB:", round(accuracy_score(bobot_set, tabel_baru), 4))
    print("Confusion matrix manual:\n", confusion_matrix(bobot_set, jumlah_utama))
    print("Laporan manual:\n", classification_report(bobot_set, jumlah_utama, zero_division=0))
    print("Prediksi manual awal:", jumlah_utama[:10].tolist())
    print("Prediksi pustaka awal:", tabel_baru[:10].tolist())
    print("Banyak keputusan berbeda:", int(np.sum(tabel_baru != jumlah_utama)))
    print("Banyak data tepat klasifikasi:", berkas_set, "dari", len(bobot_set))
    assert bobot_set.shape == jumlah_utama.shape
    assert np.isfinite(jumlah_utama).all()
    print("Perhitungan Gaussian selesai.")
    # Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
    # Log probabilitas menghindari perkalian banyak bilangan kecil.
    # Standardisasi dikerjakan sebelum parameter Gaussian dihitung.
    # Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
    # Log probabilitas menghindari perkalian banyak bilangan kecil.
    # Standardisasi dikerjakan sebelum parameter Gaussian dihitung.


fitur_baru()

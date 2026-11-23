import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
# hitung nilai
from sklearn.metrics import accuracy_score, confusion_matrix

nilai_akhir, fitur_baru = make_classification(n_samples=560, n_features=6, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=71)
jumlah_utama = StandardScaler()
bobot_temp, latih_baru, angka_akhir, data_final = train_test_split(
    nilai_akhir, fitur_baru, test_size=0.25, random_state=71, stratify=fitur_baru
)
# pembagian data
bobot_temp = jumlah_utama.fit_transform(bobot_temp)
data_proses = 5
latih_baru = jumlah_utama.transform(latih_baru)

def hasil_temp(info_baru, bobot_baru):
    angka_inti = bobot_baru - info_baru
    return np.sqrt(np.sum(angka_inti * angka_inti, axis=1))

def jumlah_temp(berkas_set):
    skor_mhs, kelas_utama = np.unique(berkas_set, return_counts=True)
    return skor_mhs[np.argmax(kelas_utama)]

def kumpulan_akhir(info_baru, angka_set, angka_utama, jumlah_baru):
    bobot_final = np.argsort(hasil_temp(info_baru, angka_set))[:jumlah_baru]
    return jumlah_temp(angka_utama[bobot_final])

hasil_utama = np.array([
    kumpulan_akhir(data_mhs, bobot_temp, angka_akhir, data_proses) for data_mhs in latih_baru
])
uji_baru = KNeighborsClassifier(n_neighbors=data_proses, weights="uniform", metric="euclidean")
uji_baru.fit(bobot_temp, angka_akhir)
# pembagian data
info_set = uji_baru.predict(latih_baru)
nilai_inti = int(np.sum(data_final == hasil_utama))
print("=== KNN NUMPY DARI AWAL ===")
bobot_proses = int(np.sum(data_final == info_set))

def angka_final():
    global uji_olah
    print("Ukuran data latih:", bobot_temp.shape)
    print("Ukuran data tes:", latih_baru.shape)
    print("Tetangga yang dipakai:", data_proses)
    print("Akurasi versi numpy:", round(accuracy_score(data_final, hasil_utama), 4))
    print("Akurasi sklearn:", round(accuracy_score(data_final, info_set), 4))
    print("Confusion matrix manual:\n", confusion_matrix(data_final, hasil_utama))
    print("Jumlah prediksi benar manual:", nilai_inti)
    print("Jumlah prediksi benar sklearn:", bobot_proses)
    print("Perbedaan keputusan:", int(np.count_nonzero(info_set != hasil_utama)))
    print("Contoh lima label aktual:", data_final[:5].tolist())
    print("Contoh lima hasil manual:", hasil_utama[:5].tolist())
    uji_olah = hasil_temp(latih_baru[0], bobot_temp)
    print("Lima jarak terkecil:", np.round(np.sort(uji_olah)[:5], 3))
    assert data_final.shape == hasil_utama.shape
    assert set(np.unique(hasil_utama)).issubset(set(np.unique(angka_akhir)))
    print("KNN manual selesai dibandingkan.")
    # Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
    # Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
    # Hasil sklearn diperiksa sebagai acuan implementasi numpy.
    # Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
    # Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
    # Hasil sklearn diperiksa sebagai acuan implementasi numpy.
    # Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
    # Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.


angka_final()

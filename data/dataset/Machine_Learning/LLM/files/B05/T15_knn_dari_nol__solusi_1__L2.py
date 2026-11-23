import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

daftar_utama, tabel_akhir = make_classification(n_samples=560, n_features=6, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=71)
latih_proses, nilai_utama, fitur_inti, hasil_proses = train_test_split(
    daftar_utama, tabel_akhir, test_size=0.25, random_state=71, stratify=tabel_akhir
)
daftar_temp = StandardScaler()
latih_proses = daftar_temp.fit_transform(latih_proses)
nilai_utama = daftar_temp.transform(nilai_utama)
skor_final = 5

def hasil_akhir(kelas_proses, prediksi_inti):
    info_olah = prediksi_inti - kelas_proses
    return np.sqrt(np.sum(info_olah * info_olah, axis=1))

def uji_olah(fitur_baru):
    nilai_olah, latih_akhir = np.unique(fitur_baru, return_counts=True)
    return nilai_olah[np.argmax(latih_akhir)]

def daftar_mhs(kelas_proses, kumpulan_set, bobot_baru, jumlah_akhir):
    uji_mhs = np.argsort(hasil_akhir(kelas_proses, kumpulan_set))[:jumlah_akhir]
    return uji_olah(bobot_baru[uji_mhs])

kumpulan_akhir = np.array([
    daftar_mhs(angka_baru, latih_proses, fitur_inti, skor_final) for angka_baru in nilai_utama
])
daftar_final = KNeighborsClassifier(n_neighbors=skor_final, weights="uniform", metric="euclidean")
daftar_final.fit(latih_proses, fitur_inti)
jumlah_temp = daftar_final.predict(nilai_utama)
data_baru = int(np.sum(kumpulan_akhir == hasil_proses))
bobot_inti = int(np.sum(jumlah_temp == hasil_proses))
print("=== KNN NUMPY DARI AWAL ===")
print("Ukuran data latih:", latih_proses.shape)
print("Ukuran data tes:", nilai_utama.shape)
print("Tetangga yang dipakai:", skor_final)
print("Akurasi versi numpy:", round(accuracy_score(hasil_proses, kumpulan_akhir), 4))
print("Akurasi sklearn:", round(accuracy_score(hasil_proses, jumlah_temp), 4))
print("Confusion matrix manual:\n", confusion_matrix(hasil_proses, kumpulan_akhir))
print("Jumlah prediksi benar manual:", data_baru)
print("Jumlah prediksi benar sklearn:", bobot_inti)
print("Perbedaan keputusan:", int(np.count_nonzero(kumpulan_akhir != jumlah_temp)))
print("Contoh lima label aktual:", hasil_proses[:5].tolist())
print("Contoh lima hasil manual:", kumpulan_akhir[:5].tolist())
jumlah_olah = hasil_akhir(nilai_utama[0], latih_proses)
print("Lima jarak terkecil:", np.round(np.sort(jumlah_olah)[:5], 3))
assert kumpulan_akhir.shape == hasil_proses.shape
assert set(np.unique(kumpulan_akhir)).issubset(set(np.unique(fitur_inti)))
print("KNN manual selesai dibandingkan.")
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.

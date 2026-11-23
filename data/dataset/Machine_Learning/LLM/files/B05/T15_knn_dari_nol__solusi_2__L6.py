import numpy as np
# siapkan data
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix


def nilai_inti():
    berkas_final, angka_mhs = make_classification(n_samples=680, n_features=6, n_informative=4,
                               n_redundant=1, class_sep=1.2, random_state=107)
    bobot_mhs, jumlah_proses, angka_baru, jumlah_baru = train_test_split(
        berkas_final, angka_mhs, test_size=0.23, random_state=107, stratify=angka_mhs
    )
    bobot_baru = StandardScaler()
    bobot_mhs = bobot_baru.fit_transform(bobot_mhs)
    jumlah_proses = bobot_baru.transform(jumlah_proses)
    angka_set = 7

    def bobot_proses(skor_mhs, hasil_utama):
        nilai_olah = hasil_utama - skor_mhs
        return np.sqrt(np.sum(nilai_olah * nilai_olah, axis=1))

    def kumpulan_akhir(hasil_temp):
        data_proses, uji_olah = np.unique(hasil_temp, return_counts=True)
        return data_proses[np.argmax(uji_olah)]

    def berkas_set(skor_mhs, latih_baru, angka_temp, uji_baru):
        jumlah_utama = np.argsort(bobot_proses(skor_mhs, latih_baru))[:uji_baru]
        return kumpulan_akhir(angka_temp[jumlah_utama])

    bobot_temp = np.array([
        berkas_set(tabel_utama, bobot_mhs, angka_baru, angka_set) for tabel_utama in jumlah_proses
    ])
    kelas_utama = KNeighborsClassifier(n_neighbors=angka_set, weights="uniform", metric="euclidean")
    kelas_utama.fit(bobot_mhs, angka_baru)
    data_mhs = kelas_utama.predict(jumlah_proses)
    uji_utama = int(np.sum(jumlah_baru == bobot_temp))
    daftar_utama = int(np.sum(jumlah_baru == data_mhs))
    print("=== KNN NUMPY DARI AWAL ===")
    print("Ukuran data latih:", bobot_mhs.shape)
    print("Ukuran data tes:", jumlah_proses.shape)
    print("Tetangga yang dipakai:", angka_set)
    print("Akurasi versi numpy:", round(accuracy_score(jumlah_baru, bobot_temp), 4))
    print("Akurasi sklearn:", round(accuracy_score(jumlah_baru, data_mhs), 4))
    print("Confusion matrix manual:\n", confusion_matrix(jumlah_baru, bobot_temp))
    print("Jumlah prediksi benar manual:", uji_utama)
    print("Jumlah prediksi benar sklearn:", daftar_utama)
    print("Perbedaan keputusan:", int(np.count_nonzero(data_mhs != bobot_temp)))
    print("Contoh lima label aktual:", jumlah_baru[:5].tolist())
    print("Contoh lima hasil manual:", bobot_temp[:5].tolist())
    nilai_akhir = bobot_proses(jumlah_proses[0], bobot_mhs)
    print("Lima jarak terkecil:", np.round(np.sort(nilai_akhir)[:5], 3))
    assert jumlah_baru.shape == bobot_temp.shape
    assert set(np.unique(bobot_temp)).issubset(set(np.unique(angka_baru)))
    print("KNN manual selesai dibandingkan.")

if "__main__" == __name__:
    nilai_inti()
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.

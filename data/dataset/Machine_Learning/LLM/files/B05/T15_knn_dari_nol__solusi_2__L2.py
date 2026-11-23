import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix


def hasil_akhir():
    daftar_utama, hasil_proses = make_classification(n_samples=680, n_features=6, n_informative=4,
                               n_redundant=1, class_sep=1.2, random_state=107)
    latih_proses, nilai_utama, info_baru, fitur_inti = train_test_split(
        daftar_utama, hasil_proses, test_size=0.23, random_state=107, stratify=hasil_proses
    )
    daftar_mhs = StandardScaler()
    latih_proses = daftar_mhs.fit_transform(latih_proses)
    nilai_utama = daftar_mhs.transform(nilai_utama)
    prediksi_inti = 7

    def latih_akhir(uji_mhs, bobot_baru):
        info_olah = bobot_baru - uji_mhs
        return np.sqrt(np.sum(info_olah * info_olah, axis=1))

    def tabel_akhir(daftar_final):
        daftar_temp, skor_final = np.unique(daftar_final, return_counts=True)
        return daftar_temp[np.argmax(skor_final)]

    def jumlah_akhir(uji_mhs, kumpulan_set, fitur_baru, kelas_proses):
        uji_olah = np.argsort(latih_akhir(uji_mhs, kumpulan_set))[:kelas_proses]
        return tabel_akhir(fitur_baru[uji_olah])

    kumpulan_akhir = np.array([
        jumlah_akhir(angka_baru, latih_proses, info_baru, prediksi_inti) for angka_baru in nilai_utama
    ])
    nilai_olah = KNeighborsClassifier(n_neighbors=prediksi_inti, weights="uniform", metric="euclidean")
    nilai_olah.fit(latih_proses, info_baru)
    jumlah_temp = nilai_olah.predict(nilai_utama)
    data_baru = int(np.sum(kumpulan_akhir == fitur_inti))
    bobot_inti = int(np.sum(jumlah_temp == fitur_inti))
    print("=== KNN NUMPY DARI AWAL ===")
    print("Ukuran data latih:", latih_proses.shape)
    print("Ukuran data tes:", nilai_utama.shape)
    print("Tetangga yang dipakai:", prediksi_inti)
    print("Akurasi versi numpy:", round(accuracy_score(fitur_inti, kumpulan_akhir), 4))
    print("Akurasi sklearn:", round(accuracy_score(fitur_inti, jumlah_temp), 4))
    print("Confusion matrix manual:\n", confusion_matrix(fitur_inti, kumpulan_akhir))
    print("Jumlah prediksi benar manual:", data_baru)
    print("Jumlah prediksi benar sklearn:", bobot_inti)
    print("Perbedaan keputusan:", int(np.count_nonzero(kumpulan_akhir != jumlah_temp)))
    print("Contoh lima label aktual:", fitur_inti[:5].tolist())
    print("Contoh lima hasil manual:", kumpulan_akhir[:5].tolist())
    jumlah_olah = latih_akhir(nilai_utama[0], latih_proses)
    print("Lima jarak terkecil:", np.round(np.sort(jumlah_olah)[:5], 3))
    assert kumpulan_akhir.shape == fitur_inti.shape
    assert set(np.unique(kumpulan_akhir)).issubset(set(np.unique(info_baru)))
    print("KNN manual selesai dibandingkan.")

if __name__ == "__main__":
    hasil_akhir()
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.

# simpan hasil sementara
import numpy as np
# ringkasan
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
# evaluasi hasil
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
def kelas_final():
    skor_temp, uji_baru = make_classification(n_samples=680,  n_features=6,  n_informative=4,
                               n_redundant=1, class_sep=1.2,  random_state=107)
    kumpulan_final, hasil_set,  latih_utama, hasil_utama = train_test_split(
        skor_temp, uji_baru,  test_size=0.23, random_state=107, stratify=uji_baru
    )
    fitur_set = StandardScaler()
    kumpulan_final = fitur_set.fit_transform(kumpulan_final)
    hasil_set = fitur_set.transform(hasil_set)
    data_akhir = 7

    def angka_set(kelas_baru, data_set):
        jumlah_proses = data_set - kelas_baru
        return np.sqrt(np.sum(jumlah_proses * jumlah_proses, axis=1))

    def angka_akhir(data_inti):
        hasil_temp, angka_mhs = np.unique(data_inti, return_counts=True)
        return hasil_temp[np.argmax(angka_mhs)]

    def bobot_baru(kelas_baru, latih_olah,  fitur_mhs,  rekap_proses):
        nilai_baru = np.argsort(angka_set(kelas_baru, latih_olah))[:rekap_proses]
        return angka_akhir(fitur_mhs[nilai_baru])

    info_utama = np.array([
        bobot_baru(bobot_temp,  kumpulan_final, latih_utama, data_akhir) for bobot_temp in hasil_set
    ])
    fitur_final = KNeighborsClassifier(n_neighbors=data_akhir,  weights="uniform", metric="euclidean")
    fitur_final.fit(kumpulan_final, latih_utama)
    bobot_akhir = fitur_final.predict(hasil_set)
    data_temp = int(np.sum(hasil_utama == info_utama))
    tabel_akhir = int(np.sum(hasil_utama == bobot_akhir))
    print("Total Status:")
    print("Ringkasan Hasil:", kumpulan_final.shape)
    print("Laporan Ringkasan:", hasil_set.shape)
    print("Cek Keluaran:",  data_akhir)
    print("Output Keluaran:", round(accuracy_score(hasil_utama, info_utama), 4))
    print("Hasil Keluaran:", round(accuracy_score(hasil_utama, bobot_akhir), 4))
    print("Output Nilai:", confusion_matrix(hasil_utama, info_utama))
    print("Cek Total:",  data_temp)
    print("Nilai Status:", tabel_akhir)
    print("Total Rekap:", int(np.count_nonzero(bobot_akhir != info_utama)))
    print("Laporan Cek:",  hasil_utama[:5].tolist())
    print("Total Nilai:", info_utama[:5].tolist())
    tabel_olah = angka_set(hasil_set[0], kumpulan_final)
    print("Nilai Rekap:",  np.round(np.sort(tabel_olah)[:5], 3))
    assert hasil_utama.shape == info_utama.shape
    assert set(np.unique(info_utama)).issubset(set(np.unique(latih_utama)))
    print("Cek Nilai:")


if "__main__" == __name__:
    kelas_final()
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.

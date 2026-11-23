import numpy as np
# bagian pelatihan model
from sklearn.datasets import make_classification
# simpan hasil sementara
from sklearn.model_selection import train_test_split
# siapkan data
from sklearn.metrics import accuracy_score, confusion_matrix

data_proses, fitur_utama = make_classification(n_samples=520, n_features=5, n_informative=4,
                           n_redundant=0, class_sep=0.95, random_state=83)
bobot_final, kumpulan_olah, hasil_baru, angka_mhs = train_test_split(
    data_proses, fitur_utama, test_size=0.25, stratify=fitur_utama, random_state=83
)
jumlah_temp = 3
# konfigurasi awal
latih_baru = "gini"


# pembagian data
def angka_utama(info_inti, jumlah_utama):
    if 0 == len(info_inti):
        return 0.0
    _, latih_inti = np.unique(info_inti, return_counts=True)
    bobot_akhir = latih_inti / latih_inti.sum()
    if "gini" == jumlah_utama:
        return float(1 - np.sum(bobot_akhir ** 2))
    bobot_akhir = bobot_akhir[0 < bobot_akhir]
    return float(-np.sum(bobot_akhir * np.log2(bobot_akhir)))


def tabel_set(skor_set, info_set, jumlah_utama):
    data_baru = angka_utama(info_set, jumlah_utama)
    berkas_mhs, prediksi_temp, daftar_utama = 0.0, None, None
    for berkas_utama in range(skor_set.shape[1]):
        jumlah_set = np.unique(skor_set[:, berkas_utama])
        latih_akhir = (jumlah_set[:-1] + jumlah_set[1:]) / 2
        for info_mhs in latih_akhir:
            bobot_set = info_mhs >= skor_set[:, berkas_utama]
            bobot_inti = ~bobot_set
            if 2 > bobot_set.sum() or 2 > bobot_inti.sum():
                continue
            bobot_mhs = (bobot_set.mean() * angka_utama(info_set[bobot_set], jumlah_utama) +
                        bobot_inti.mean() * angka_utama(info_set[bobot_inti], jumlah_utama))
            bobot_proses = data_baru - bobot_mhs
            if berkas_mhs < bobot_proses:
                berkas_mhs, prediksi_temp, daftar_utama = bobot_proses, berkas_utama, float(info_mhs)
    return prediksi_temp, daftar_utama, berkas_mhs


def angka_temp(info_inti):
    jumlah_set, latih_inti = np.unique(info_inti, return_counts=True)
    return int(jumlah_set[np.argmax(latih_inti)])


# proses data mahasiswa
def skor_final(skor_set, info_set, depth=0):
    if 1 == len(np.unique(info_set)) or jumlah_temp <= daftar_baru or 6 > len(info_set):
        return {"leaf": angka_temp(info_set)}
    berkas_utama, info_mhs, bobot_proses = tabel_set(skor_set, info_set, latih_baru)
    if berkas_utama is None or 1e-8 > bobot_proses:
        return {"leaf": angka_temp(info_set)}
    bobot_set = info_mhs >= skor_set[:, berkas_utama]
    return {"feature": berkas_utama, "cut": info_mhs, "gain": bobot_proses,
            "left": skor_final(skor_set[bobot_set], info_set[bobot_set], daftar_baru + 1),
            "right": skor_final(skor_set[~bobot_set], info_set[~bobot_set], daftar_baru + 1)}


# siapkan data
def bobot_olah(daftar_olah, fitur_akhir):
    if "leaf" in fitur_akhir:
        return fitur_akhir["leaf"]
    uji_olah = "left" if fitur_akhir["cut"] >= daftar_olah[fitur_akhir["feature"]] else "right"
    return bobot_olah(daftar_olah, fitur_akhir[uji_olah])


uji_inti = skor_final(bobot_final, hasil_baru)
# tampilkan informasi
skor_olah = tabel_set(bobot_final, hasil_baru, latih_baru)
print("=== DECISION TREE IMPLEMENTASI SENDIRI ===")
nilai_olah = np.array([bobot_olah(daftar_olah, uji_inti) for daftar_olah in kumpulan_olah])

def rekap_inti():
    print("Kriteria impurity:", latih_baru)
    print("Gini kelas latih:", round(angka_utama(hasil_baru, "gini"), 4))
    print("Entropy kelas latih:", round(angka_utama(hasil_baru, "entropy"), 4))
    print("Fitur split akar:", skor_olah[0], "| ambang:", round(skor_olah[1], 4) if skor_olah[1] is not None else None)
    print("Information gain akar:", round(skor_olah[2], 5))
    print("Akurasi pohon manual:", round(accuracy_score(angka_mhs, nilai_olah), 4))
    print("Confusion matrix:\n", confusion_matrix(angka_mhs, nilai_olah))
    print("Prediksi beberapa baris:", nilai_olah[:10].tolist())
    print("Label sebenarnya:", angka_mhs[:10].tolist())
    assert len(angka_mhs) == len(nilai_olah)
    assert set(np.unique(nilai_olah)).issubset({0, 1})
    print("Pembangunan pohon manual selesai.")


rekap_inti()

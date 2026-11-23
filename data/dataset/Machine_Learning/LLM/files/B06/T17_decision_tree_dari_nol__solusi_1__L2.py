import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

latih_olah, prediksi_inti = make_classification(n_samples=520, n_features=5, n_informative=4,
                           n_redundant=0, class_sep=0.95, random_state=83)
bobot_baru, kelas_baru, nilai_baru, jumlah_inti = train_test_split(
    latih_olah, prediksi_inti, test_size=0.25, stratify=prediksi_inti, random_state=83
)
jumlah_final = "gini"
hasil_akhir = 3


def berkas_temp(latih_utama, data_final):
    if len(latih_utama) == 0:
        return 0.0
    _, prediksi_akhir = np.unique(latih_utama, return_counts=True)
    kelas_final = prediksi_akhir / prediksi_akhir.sum()
    if data_final == "gini":
        return float(1 - np.sum(kelas_final ** 2))
    kelas_final = kelas_final[kelas_final > 0]
    return float(-np.sum(kelas_final * np.log2(kelas_final)))


def angka_set(kumpulan_baru, hasil_baru, data_final):
    angka_utama = berkas_temp(hasil_baru, data_final)
    jumlah_mhs, jumlah_olah, berkas_olah = 0.0, None, None
    for nilai_olah in range(kumpulan_baru.shape[1]):
        kumpulan_final = np.unique(kumpulan_baru[:, nilai_olah])
        skor_set = (kumpulan_final[:-1] + kumpulan_final[1:]) / 2
        for angka_final in skor_set:
            info_final = kumpulan_baru[:, nilai_olah] <= angka_final
            nilai_proses = ~info_final
            if info_final.sum() < 2 or nilai_proses.sum() < 2:
                continue
            hasil_utama = (info_final.mean() * berkas_temp(hasil_baru[info_final], data_final) +
                        nilai_proses.mean() * berkas_temp(hasil_baru[nilai_proses], data_final))
            daftar_temp = angka_utama - hasil_utama
            if daftar_temp > jumlah_mhs:
                jumlah_mhs, jumlah_olah, berkas_olah = daftar_temp, nilai_olah, float(angka_final)
    return jumlah_olah, berkas_olah, jumlah_mhs


def skor_temp(latih_utama):
    kumpulan_final, prediksi_akhir = np.unique(latih_utama, return_counts=True)
    return int(kumpulan_final[np.argmax(prediksi_akhir)])


def nilai_temp(kumpulan_baru, hasil_baru, depth=0):
    if len(np.unique(hasil_baru)) == 1 or skor_inti >= hasil_akhir or len(hasil_baru) < 6:
        return {"leaf": skor_temp(hasil_baru)}
    nilai_olah, angka_final, daftar_temp = angka_set(kumpulan_baru, hasil_baru, jumlah_final)
    if nilai_olah is None or daftar_temp < 1e-8:
        return {"leaf": skor_temp(hasil_baru)}
    info_final = kumpulan_baru[:, nilai_olah] <= angka_final
    return {"feature": nilai_olah, "cut": angka_final, "gain": daftar_temp,
            "left": nilai_temp(kumpulan_baru[info_final], hasil_baru[info_final], skor_inti + 1),
            "right": nilai_temp(kumpulan_baru[~info_final], hasil_baru[~info_final], skor_inti + 1)}


def tabel_temp(prediksi_set, fitur_set):
    if "leaf" in fitur_set:
        return fitur_set["leaf"]
    uji_olah = "left" if prediksi_set[fitur_set["feature"]] <= fitur_set["cut"] else "right"
    return tabel_temp(prediksi_set, fitur_set[uji_olah])


skor_akhir = angka_set(bobot_baru, nilai_baru, jumlah_final)
fitur_akhir = nilai_temp(bobot_baru, nilai_baru)
kelas_temp = np.array([tabel_temp(prediksi_set, fitur_akhir) for prediksi_set in kelas_baru])
print("=== DECISION TREE IMPLEMENTASI SENDIRI ===")
print("Kriteria impurity:", jumlah_final)
print("Gini kelas latih:", round(berkas_temp(nilai_baru, "gini"), 4))
print("Entropy kelas latih:", round(berkas_temp(nilai_baru, "entropy"), 4))
print("Fitur split akar:", skor_akhir[0], "| ambang:", round(skor_akhir[1], 4) if skor_akhir[1] is not None else None)
print("Information gain akar:", round(skor_akhir[2], 5))
print("Akurasi pohon manual:", round(accuracy_score(jumlah_inti, kelas_temp), 4))
print("Confusion matrix:\n", confusion_matrix(jumlah_inti, kelas_temp))
print("Prediksi beberapa baris:", kelas_temp[:10].tolist())
print("Label sebenarnya:", jumlah_inti[:10].tolist())
assert len(kelas_temp) == len(jumlah_inti)
assert set(np.unique(kelas_temp)).issubset({0, 1})
print("Pembangunan pohon manual selesai.")

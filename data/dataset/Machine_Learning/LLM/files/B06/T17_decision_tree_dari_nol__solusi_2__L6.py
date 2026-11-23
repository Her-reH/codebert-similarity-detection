import numpy as np
# konfigurasi awal
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix


# hitung nilai
def tabel_set():
    rekap_olah, angka_inti = make_classification(n_samples=610, n_features=5, n_informative=4,
                               n_redundant=0, class_sep=1.1, random_state=127)
    jumlah_temp, data_akhir, bobot_mhs, jumlah_set = train_test_split(
        rekap_olah, angka_inti, test_size=0.23, stratify=angka_inti, random_state=127
    )
    uji_akhir = "entropy"
    daftar_olah = 4


    def daftar_baru(bobot_proses, angka_set):
        if 0 == len(bobot_proses):
            return 0.0
        _, prediksi_temp = np.unique(bobot_proses, return_counts=True)
        jumlah_utama = prediksi_temp / prediksi_temp.sum()
        if "gini" == angka_set:
            return float(1 - np.sum(jumlah_utama ** 2))
        jumlah_utama = jumlah_utama[0 < jumlah_utama]
        return float(-np.sum(jumlah_utama * np.log2(jumlah_utama)))


    def latih_inti(bobot_set, bobot_inti, angka_set):
        fitur_akhir = daftar_baru(bobot_inti, angka_set)
        bobot_final, kumpulan_olah, data_proses = 0.0, None, None
        for daftar_utama in range(bobot_set.shape[1]):
            info_inti = np.unique(bobot_set[:, daftar_utama])
            uji_olah = (info_inti[:-1] + info_inti[1:]) / 2
            for berkas_mhs in uji_olah:
                skor_final = berkas_mhs >= bobot_set[:, daftar_utama]
                bobot_olah = ~skor_final
                if 2 > skor_final.sum() or 2 > bobot_olah.sum():
                    continue
                rekap_inti = (skor_final.mean() * daftar_baru(bobot_inti[skor_final], angka_set) +
                            bobot_olah.mean() * daftar_baru(bobot_inti[bobot_olah], angka_set))
                angka_final = fitur_akhir - rekap_inti
                if bobot_final < angka_final:
                    bobot_final, kumpulan_olah, data_proses = angka_final, daftar_utama, float(berkas_mhs)
        return kumpulan_olah, data_proses, bobot_final


    def info_baru(bobot_proses):
        info_inti, prediksi_temp = np.unique(bobot_proses, return_counts=True)
        return int(info_inti[np.argmax(prediksi_temp)])


    def latih_akhir(bobot_set, bobot_inti, depth=0):
        if 1 == len(np.unique(bobot_inti)) or daftar_olah <= berkas_utama or 6 > len(bobot_inti):
            return {"leaf": info_baru(bobot_inti)}
        daftar_utama, berkas_mhs, angka_final = latih_inti(bobot_set, bobot_inti, uji_akhir)
        if daftar_utama is None or 1e-8 > angka_final:
            return {"leaf": info_baru(bobot_inti)}
        skor_final = berkas_mhs >= bobot_set[:, daftar_utama]
        return {"feature": daftar_utama, "cut": berkas_mhs, "gain": angka_final,
                "left": latih_akhir(bobot_set[skor_final], bobot_inti[skor_final], berkas_utama + 1),
                "right": latih_akhir(bobot_set[~skor_final], bobot_inti[~skor_final], berkas_utama + 1)}


    def data_baru(nilai_olah, skor_set):
        if "leaf" in skor_set:
            return skor_set["leaf"]
        skor_olah = "left" if skor_set["cut"] >= nilai_olah[skor_set["feature"]] else "right"
        return data_baru(nilai_olah, skor_set[skor_olah])


    latih_baru = latih_inti(jumlah_temp, bobot_mhs, uji_akhir)
    bobot_akhir = latih_akhir(jumlah_temp, bobot_mhs)
    uji_inti = np.array([data_baru(nilai_olah, bobot_akhir) for nilai_olah in data_akhir])
    print("=== DECISION TREE IMPLEMENTASI SENDIRI ===")
    print("Kriteria impurity:", uji_akhir)
    print("Gini kelas latih:", round(daftar_baru(bobot_mhs, "gini"), 4))
    print("Entropy kelas latih:", round(daftar_baru(bobot_mhs, "entropy"), 4))
    print("Fitur split akar:", latih_baru[0], "| ambang:", round(latih_baru[1], 4) if latih_baru[1] is not None else None)
    print("Information gain akar:", round(latih_baru[2], 5))
    print("Akurasi pohon manual:", round(accuracy_score(jumlah_set, uji_inti), 4))
    print("Confusion matrix:\n", confusion_matrix(jumlah_set, uji_inti))
    print("Prediksi beberapa baris:", uji_inti[:10].tolist())
    print("Label sebenarnya:", jumlah_set[:10].tolist())
    assert len(jumlah_set) == len(uji_inti)
    assert set(np.unique(uji_inti)).issubset({0, 1})
    print("Pembangunan pohon manual selesai.")

# pembagian data
if "__main__" == __name__:
    tabel_set()

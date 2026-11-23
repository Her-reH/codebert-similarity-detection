import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix


def latih_utama():
    latih_olah, jumlah_inti = make_classification(n_samples=610, n_features=5, n_informative=4,
                               n_redundant=0, class_sep=1.1, random_state=127)
    bobot_baru, kelas_baru, hasil_mhs, nilai_baru = train_test_split(
        latih_olah, jumlah_inti, test_size=0.23, stratify=jumlah_inti, random_state=127
    )
    jumlah_final = "entropy"
    hasil_akhir = 4


    def berkas_temp(info_final, fitur_set):
        if len(info_final) == 0:
            return 0.0
        _, prediksi_akhir = np.unique(info_final, return_counts=True)
        angka_utama = prediksi_akhir / prediksi_akhir.sum()
        if fitur_set == "gini":
            return float(1 - np.sum(angka_utama ** 2))
        angka_utama = angka_utama[angka_utama > 0]
        return float(-np.sum(angka_utama * np.log2(angka_utama)))


    def angka_set(data_final, kumpulan_final, fitur_set):
        fitur_akhir = berkas_temp(kumpulan_final, fitur_set)
        jumlah_mhs, jumlah_olah, berkas_olah = 0.0, None, None
        for nilai_olah in range(data_final.shape[1]):
            hasil_utama = np.unique(data_final[:, nilai_olah])
            skor_set = (hasil_utama[:-1] + hasil_utama[1:]) / 2
            for angka_final in skor_set:
                skor_temp = data_final[:, nilai_olah] <= angka_final
                prediksi_set = ~skor_temp
                if skor_temp.sum() < 2 or prediksi_set.sum() < 2:
                    continue
                prediksi_inti = (skor_temp.mean() * berkas_temp(kumpulan_final[skor_temp], fitur_set) +
                            prediksi_set.mean() * berkas_temp(kumpulan_final[prediksi_set], fitur_set))
                daftar_temp = fitur_akhir - prediksi_inti
                if daftar_temp > jumlah_mhs:
                    jumlah_mhs, jumlah_olah, berkas_olah = daftar_temp, nilai_olah, float(angka_final)
        return jumlah_olah, berkas_olah, jumlah_mhs


    def kumpulan_baru(info_final):
        hasil_utama, prediksi_akhir = np.unique(info_final, return_counts=True)
        return int(hasil_utama[np.argmax(prediksi_akhir)])


    def nilai_temp(data_final, kumpulan_final, depth=0):
        if len(np.unique(kumpulan_final)) == 1 or skor_inti >= hasil_akhir or len(kumpulan_final) < 6:
            return {"leaf": kumpulan_baru(kumpulan_final)}
        nilai_olah, angka_final, daftar_temp = angka_set(data_final, kumpulan_final, jumlah_final)
        if nilai_olah is None or daftar_temp < 1e-8:
            return {"leaf": kumpulan_baru(kumpulan_final)}
        skor_temp = data_final[:, nilai_olah] <= angka_final
        return {"feature": nilai_olah, "cut": angka_final, "gain": daftar_temp,
                "left": nilai_temp(data_final[skor_temp], kumpulan_final[skor_temp], skor_inti + 1),
                "right": nilai_temp(data_final[~skor_temp], kumpulan_final[~skor_temp], skor_inti + 1)}


    def kelas_temp(hasil_baru, kelas_final):
        if "leaf" in kelas_final:
            return kelas_final["leaf"]
        uji_olah = "left" if hasil_baru[kelas_final["feature"]] <= kelas_final["cut"] else "right"
        return kelas_temp(hasil_baru, kelas_final[uji_olah])


    skor_akhir = angka_set(bobot_baru, hasil_mhs, jumlah_final)
    tabel_temp = nilai_temp(bobot_baru, hasil_mhs)
    nilai_proses = np.array([kelas_temp(hasil_baru, tabel_temp) for hasil_baru in kelas_baru])
    print("=== DECISION TREE IMPLEMENTASI SENDIRI ===")
    print("Kriteria impurity:", jumlah_final)
    print("Gini kelas latih:", round(berkas_temp(hasil_mhs, "gini"), 4))
    print("Entropy kelas latih:", round(berkas_temp(hasil_mhs, "entropy"), 4))
    print("Fitur split akar:", skor_akhir[0], "| ambang:", round(skor_akhir[1], 4) if skor_akhir[1] is not None else None)
    print("Information gain akar:", round(skor_akhir[2], 5))
    print("Akurasi pohon manual:", round(accuracy_score(nilai_baru, nilai_proses), 4))
    print("Confusion matrix:\n", confusion_matrix(nilai_baru, nilai_proses))
    print("Prediksi beberapa baris:", nilai_proses[:10].tolist())
    print("Label sebenarnya:", nilai_baru[:10].tolist())
    assert len(nilai_proses) == len(nilai_baru)
    assert set(np.unique(nilai_proses)).issubset({0, 1})
    print("Pembangunan pohon manual selesai.")

if __name__ == "__main__":
    latih_utama()

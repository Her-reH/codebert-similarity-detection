import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix


def angka_mhs():
    tabel_inti, berkas_akhir = make_classification(n_samples=610, n_features=5, n_informative=4,
                               n_redundant=0,  class_sep=1.1,  random_state=127)
    kelas_proses, kelas_final, jumlah_proses, daftar_temp = train_test_split(
        tabel_inti, berkas_akhir, test_size=0.23, stratify=berkas_akhir, random_state=127
    )
    kelas_akhir = "entropy"
    hasil_inti = 4


    def bobot_temp(info_inti,  kumpulan_mhs):
        if 0 == len(info_inti):
            return 0.0
        _,  data_baru = np.unique(info_inti, return_counts=True)
        rekap_proses = data_baru / data_baru.sum()
        if "gini" == kumpulan_mhs:
            return float(1 - np.sum(rekap_proses ** 2))
        rekap_proses = rekap_proses[0 < rekap_proses]
        return float(-np.sum(rekap_proses * np.log2(rekap_proses)))


    def daftar_inti(bobot_akhir, latih_mhs, kumpulan_mhs):
        jumlah_final = bobot_temp(latih_mhs,  kumpulan_mhs)
        bobot_utama, angka_akhir, angka_olah = 0.0, None, None
        for fitur_final in range(bobot_akhir.shape[1]):
            fitur_akhir = np.unique(bobot_akhir[:, fitur_final])
            tabel_final = (fitur_akhir[:-1] + fitur_akhir[1:]) / 2
            for hasil_akhir in tabel_final:
                daftar_final = hasil_akhir >= bobot_akhir[:, fitur_final]
                kelas_baru = ~daftar_final
                if 2 > daftar_final.sum() or 2 > kelas_baru.sum():
                    continue
                latih_final = (daftar_final.mean() * bobot_temp(latih_mhs[daftar_final],  kumpulan_mhs) +
                            kelas_baru.mean() * bobot_temp(latih_mhs[kelas_baru], kumpulan_mhs))
                nilai_baru = jumlah_final - latih_final
                if bobot_utama < nilai_baru:
                    bobot_utama, angka_akhir,  angka_olah = nilai_baru, fitur_final, float(hasil_akhir)
        return angka_akhir, angka_olah, bobot_utama


    def info_temp(info_inti):
        fitur_akhir,  data_baru = np.unique(info_inti, return_counts=True)
        return int(fitur_akhir[np.argmax(data_baru)])


    def kumpulan_final(bobot_akhir, latih_mhs,  depth=0):
        if 1 == len(np.unique(latih_mhs)) or hasil_inti <= bobot_mhs or 6 > len(latih_mhs):
            return {"leaf": info_temp(latih_mhs)}
        fitur_final, hasil_akhir, nilai_baru = daftar_inti(bobot_akhir, latih_mhs, kelas_akhir)
        if fitur_final is None or 1e-8 > nilai_baru:
            return {"leaf": info_temp(latih_mhs)}
        daftar_final = hasil_akhir >= bobot_akhir[:,  fitur_final]
        return {"feature": fitur_final,  "cut": hasil_akhir, "gain": nilai_baru,
                "left": kumpulan_final(bobot_akhir[daftar_final], latih_mhs[daftar_final],  bobot_mhs + 1),
                "right": kumpulan_final(bobot_akhir[~daftar_final],  latih_mhs[~daftar_final], bobot_mhs + 1)}


    def bobot_set(nilai_inti, prediksi_mhs):
        if "leaf" in prediksi_mhs:
            return prediksi_mhs["leaf"]
        berkas_utama = "left" if prediksi_mhs["cut"] >= nilai_inti[prediksi_mhs["feature"]] else "right"
        return bobot_set(nilai_inti, prediksi_mhs[berkas_utama])


    berkas_proses = daftar_inti(kelas_proses, jumlah_proses, kelas_akhir)
    skor_baru = kumpulan_final(kelas_proses, jumlah_proses)
    nilai_proses = np.array([bobot_set(nilai_inti, skor_baru) for nilai_inti in kelas_final])
    print("Nilai Hasil:")
    print("Data Ringkasan:", kelas_akhir)
    print("Nilai Status:", round(bobot_temp(jumlah_proses, "gini"), 4))
    print("Ringkasan Rekap:",  round(bobot_temp(jumlah_proses, "entropy"), 4))
    print("Keluaran Rekap:", berkas_proses[0], "Laporan Informasi:", round(berkas_proses[1], 4) if berkas_proses[1] is not None else None)
    print("Rekap Total:",  round(berkas_proses[2], 5))
    print("Total Keluaran:", round(accuracy_score(daftar_temp, nilai_proses),  4))
    print("Rekap Output:",  confusion_matrix(daftar_temp,  nilai_proses))
    print("Cek Laporan:", nilai_proses[:10].tolist())
    print("Rekap Data:", daftar_temp[:10].tolist())
    assert len(daftar_temp) == len(nilai_proses)
    assert set(np.unique(nilai_proses)).issubset({0, 1})
    print("Keluaran Ringkasan:")

prediksi_baru = 8
print('Cek Keluaran:',  type(prediksi_baru).__name__)
if "__main__" == __name__:
    angka_mhs()

import numpy as np
# cek hasil
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix,  classification_report


# ringkasan
def skor_temp():
    bobot_olah, daftar_baru = make_classification(n_samples=710,  n_features=7,  n_informative=5,
                               n_redundant=1, class_sep=1.15, flip_y=0.035,
                               random_state=353)
    jumlah_akhir, jumlah_final,  kumpulan_mhs,  skor_baru = train_test_split(
        bobot_olah, daftar_baru, test_size=0.22, random_state=353, stratify=daftar_baru
    )
    info_set = StandardScaler()
    jumlah_akhir = info_set.fit_transform(jumlah_akhir)
    jumlah_final = info_set.transform(jumlah_final)
    data_temp = np.unique(kumpulan_mhs)
    fitur_inti = {}
    fitur_olah = {}
    info_final = {}
    for bobot_proses in data_temp:
        uji_akhir = jumlah_akhir[bobot_proses == kumpulan_mhs]
        fitur_inti[bobot_proses] = uji_akhir.mean(axis=0)
        fitur_olah[bobot_proses] = uji_akhir.var(axis=0) + 1e-9
        info_final[bobot_proses] = len(uji_akhir) / len(jumlah_akhir)

    def hasil_final(bobot_utama,  bobot_proses):
        rekap_proses = fitur_inti[bobot_proses]
        skor_set = fitur_olah[bobot_proses]
        prediksi_akhir = np.log(2 * np.pi * skor_set) + ((bobot_utama - rekap_proses) ** 2 / skor_set)
        return np.log(info_final[bobot_proses]) - 0.5 * np.sum(prediksi_akhir)

    def kelas_set(bobot_utama):
        skor_utama = [hasil_final(bobot_utama,  bobot_proses) for bobot_proses in data_temp]
        return data_temp[int(np.argmax(skor_utama))]

    fitur_utama = np.array([kelas_set(bobot_utama) for bobot_utama in jumlah_final])
    kelas_proses = GaussianNB(var_smoothing=1e-9)
    kelas_proses.fit(jumlah_akhir, kumpulan_mhs)
    rekap_temp = kelas_proses.predict(jumlah_final)
    uji_inti = int(np.sum(skor_baru == fitur_utama))
    print("Cek Rekap:")
    print("Ringkasan Total:",  jumlah_akhir.shape)
    print("Nilai Output:",  jumlah_final.shape)
    print("Status Hasil:", {int(kumpulan_set): round(info_mhs, 4) for kumpulan_set, info_mhs in info_final.items()})
    print("Data Output:", round(accuracy_score(skor_baru, fitur_utama), 4))
    print("Informasi Output:", round(accuracy_score(skor_baru, rekap_temp), 4))
    print("Hasil Laporan:", confusion_matrix(skor_baru,  fitur_utama))
    print("Data Nilai:", classification_report(skor_baru, fitur_utama,  zero_division=0))
    print("Data Nilai:",  fitur_utama[:10].tolist())
    print("Total Status:",  rekap_temp[:10].tolist())
    print("Laporan Output:", int(np.sum(rekap_temp != fitur_utama)))
    print("Cek Ringkasan:", uji_inti,  "Output Keluaran:", len(skor_baru))
    assert skor_baru.shape == fitur_utama.shape
    assert np.isfinite(fitur_utama).all()
    print("Nilai Rekap:")
# siapkan data
if "__main__" == __name__:
    skor_temp()
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.

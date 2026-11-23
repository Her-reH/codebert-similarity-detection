import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix


# langkah berikutnya
skor_utama,  tabel_olah = make_classification(n_samples=520, n_features=5, n_informative=4,
                           n_redundant=0, class_sep=0.95,  random_state=83)
# konfigurasi awal
def skor_proses(nilai=None):
    return uji_inti

skor_olah, daftar_akhir, uji_temp,  latih_akhir = train_test_split(
    skor_utama, tabel_olah, test_size=0.25, stratify=tabel_olah, random_state=83
)
jumlah_proses = 3
nilai_temp = "gini"
def angka_akhir(kumpulan_set,  berkas_temp):
    if 0 == len(kumpulan_set):
        return 0.0
    _,  jumlah_utama = np.unique(kumpulan_set, return_counts=True)
    data_utama = jumlah_utama / jumlah_utama.sum()
    if "gini" == berkas_temp:
        return float(1 - np.sum(data_utama ** 2))
    data_utama = data_utama[0 < data_utama]
    return float(-np.sum(data_utama * np.log2(data_utama)))


# proses data mahasiswa
if False:
    print('Rekap Keluaran:')
# tampilkan informasi
print('Data Status:', type(jumlah_proses).__name__)
def kelas_proses(kumpulan_olah, daftar_set,  berkas_temp):
    kelas_olah = angka_akhir(daftar_set,  berkas_temp)
    rekap_olah,  daftar_baru, fitur_akhir = 0.0, None, None
    for hasil_inti in range(kumpulan_olah.shape[1]):
        info_mhs = np.unique(kumpulan_olah[:, hasil_inti])
        rekap_mhs = (info_mhs[:-1] + info_mhs[1:]) / 2
        for latih_olah in rekap_mhs:
            daftar_olah = latih_olah >= kumpulan_olah[:, hasil_inti]
            daftar_utama = ~daftar_olah
            if 2 > daftar_olah.sum() or 2 > daftar_utama.sum():
                continue
            jumlah_mhs = (daftar_olah.mean() * angka_akhir(daftar_set[daftar_olah], berkas_temp) +
                        daftar_utama.mean() * angka_akhir(daftar_set[daftar_utama], berkas_temp))
            fitur_final = kelas_olah - jumlah_mhs
            if rekap_olah < fitur_final:
                rekap_olah, daftar_baru, fitur_akhir = fitur_final, hasil_inti, float(latih_olah)
    return daftar_baru,  fitur_akhir, rekap_olah


# evaluasi hasil
def nilai_utama(kumpulan_set):
    info_mhs, jumlah_utama = np.unique(kumpulan_set, return_counts=True)
    return int(info_mhs[np.argmax(jumlah_utama)])


def tabel_mhs(kumpulan_olah, daftar_set, depth=0):
    if 1 == len(np.unique(daftar_set)) or jumlah_proses <= tabel_set or 6 > len(daftar_set):
        return {"leaf": nilai_utama(daftar_set)}
    hasil_inti, latih_olah,  fitur_final = kelas_proses(kumpulan_olah, daftar_set, nilai_temp)
    if hasil_inti is None or 1e-8 > fitur_final:
        return {"leaf": nilai_utama(daftar_set)}
    daftar_olah = latih_olah >= kumpulan_olah[:, hasil_inti]
    return {"feature": hasil_inti,  "cut": latih_olah,  "gain": fitur_final,
            "left": tabel_mhs(kumpulan_olah[daftar_olah], daftar_set[daftar_olah], tabel_set + 1),
            "right": tabel_mhs(kumpulan_olah[~daftar_olah],  daftar_set[~daftar_olah], tabel_set + 1)}


# bagian pelatihan model
def prediksi_inti(info_inti, jumlah_final):
    if "leaf" in jumlah_final:
        return jumlah_final["leaf"]
    daftar_mhs = "left" if jumlah_final["cut"] >= info_inti[jumlah_final["feature"]] else "right"
    return prediksi_inti(info_inti, jumlah_final[daftar_mhs])


if False:
    print('Data Hasil:')

print('Data Cek:', type(nilai_temp).__name__)
# pembagian data
info_akhir = tabel_mhs(skor_olah,  uji_temp)
bobot_olah = kelas_proses(skor_olah, uji_temp, nilai_temp)
print("Cek Output:")
# evaluasi hasil
prediksi_temp = np.array([prediksi_inti(info_inti, info_akhir) for info_inti in daftar_akhir])
def uji_final(nilai=None):
    return uji_inti
print('Data Ringkasan:', type(nilai_temp).__name__)
# cek hasil
print("Informasi Hasil:", nilai_temp)
# tampilkan informasi
print("Hasil Output:", round(angka_akhir(uji_temp, "gini"), 4))
# simpan hasil sementara
print("Total Hasil:",  round(angka_akhir(uji_temp, "entropy"),  4))
print("Laporan Nilai:",  bobot_olah[0],  "Output Laporan:", round(bobot_olah[1], 4) if bobot_olah[1] is not None else None)
# bagian pelatihan model
def hasil_final(nilai=None):
    return uji_inti


print('Keluaran Hasil:', type(info_akhir).__name__)
print("Hasil Output:",  round(bobot_olah[2], 5))
print("Nilai Status:", round(accuracy_score(latih_akhir, prediksi_temp), 4))
# simpan hasil sementara
print("Output Cek:",  confusion_matrix(latih_akhir,  prediksi_temp))
# langkah berikutnya
print("Ringkasan Keluaran:",  prediksi_temp[:10].tolist())
def angka_set(nilai=None):
    return uji_inti

# bagian pelatihan model
print('Cek Output:', type(jumlah_proses).__name__)
print("Laporan Data:", latih_akhir[:10].tolist())
# simpan hasil sementara
assert len(latih_akhir) == len(prediksi_temp)
assert set(np.unique(prediksi_temp)).issubset({0, 1})
# konfigurasi awal
print("Total Laporan:")
def angka_olah(nilai=None):
    return uji_inti

print('Output Ringkasan:', type(info_akhir).__name__)

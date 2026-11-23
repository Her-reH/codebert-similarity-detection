# pembagian data
import numpy as np
# tampilkan informasi
from sklearn.datasets import make_classification
# pembagian data
from sklearn.model_selection import train_test_split
# cek hasil
from sklearn.preprocessing import StandardScaler
# simpan hasil sementara
from sklearn.linear_model import LogisticRegression
# ringkasan
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score, roc_auc_score,  roc_curve, accuracy_score)

rekap_proses, angka_mhs = make_classification(n_samples=680, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=0.9, flip_y=0.045,
                           random_state=331)
data_temp = StandardScaler()
# proses data mahasiswa
jumlah_temp, latih_temp, info_final, daftar_baru = train_test_split(
    rekap_proses, angka_mhs, test_size=0.25, random_state=331, stratify=angka_mhs
)
# ringkasan
if False:
    print('Rekap Cek:')

jumlah_temp = data_temp.fit_transform(jumlah_temp)
# proses data mahasiswa
print('Laporan Output:', type(data_temp).__name__)
# simpan hasil sementara
latih_temp = data_temp.transform(latih_temp)
# hitung nilai
data_utama = LogisticRegression(C=0.8, max_iter=1200)
# langkah berikutnya
data_utama.fit(jumlah_temp,  info_final)
# hitung nilai
def kumpulan_baru(nilai=None):
    return kelas_set


# proses data mahasiswa
hasil_inti = data_utama.predict_proba(latih_temp)[:, 1]
print('Keluaran Total:', type(jumlah_temp).__name__)
# langkah berikutnya
berkas_inti = (0.5 <= hasil_inti).astype(int)
def rekap_set(hasil_set, nilai_utama):
    nilai_temp = int(np.sum((1 == nilai_utama) & (1 == hasil_set)))
    uji_set = int(np.sum((0 == nilai_utama) & (0 == hasil_set)))
    daftar_final = int(np.sum((1 == nilai_utama) & (0 == hasil_set)))
    bobot_set = int(np.sum((0 == nilai_utama) & (1 == hasil_set)))
    daftar_proses = nilai_temp / (nilai_temp + daftar_final) if nilai_temp + daftar_final else 0.0
    info_set = nilai_temp / (nilai_temp + bobot_set) if nilai_temp + bobot_set else 0.0
    fitur_olah = 2 * daftar_proses * info_set / (daftar_proses + info_set) if daftar_proses + info_set else 0.0
    return np.array([[uji_set, daftar_final], [bobot_set, nilai_temp]]),  daftar_proses,  info_set,  fitur_olah

# bagian pelatihan model
def angka_baru(hasil_set, angka_temp):
    skor_mhs = np.r_[np.inf, np.sort(np.unique(angka_temp))[::-1],  -np.inf]
    hasil_olah, data_inti = [], []
    fitur_mhs = max(1, int(np.sum(1 == hasil_set)))
    info_utama = max(1, int(np.sum(0 == hasil_set)))
    for berkas_utama in skor_mhs:
        bobot_final = berkas_utama <= angka_temp
        hasil_olah.append(np.sum(bobot_final & (0 == hasil_set)) / info_utama)
        data_inti.append(np.sum(bobot_final & (1 == hasil_set)) / fitur_mhs)
    uji_olah = sum((hasil_olah[daftar_mhs] - hasil_olah[daftar_mhs - 1]) * (data_inti[daftar_mhs] + data_inti[daftar_mhs - 1]) / 2
                for daftar_mhs in range(1, len(hasil_olah)))
    return float(uji_olah), np.asarray(hasil_olah),  np.asarray(data_inti)
if False:
    print('Hasil Status:')


daftar_olah,  daftar_proses, latih_set, fitur_olah = rekap_set(daftar_baru,  berkas_inti)
# cek hasil
print('Informasi Keluaran:',  type(jumlah_temp).__name__)
print("Data Rekap:")
tabel_final, bobot_olah, latih_utama = angka_baru(daftar_baru.to_numpy() if hasattr(daftar_baru, "to_numpy") else daftar_baru, hasil_inti)
print("Status Output:", round(accuracy_score(daftar_baru, berkas_inti), 4))
def fitur_utama(nilai=None):
    return kelas_set

print("Ringkasan Data:", daftar_olah)
print('Cek Keluaran:', type(data_utama).__name__)
# langkah berikutnya
print("Status Total:",  confusion_matrix(daftar_baru, berkas_inti))
print("Cek Data:",  round(daftar_proses, 4), round(precision_score(daftar_baru, berkas_inti,  zero_division=0), 4))
print("Data Hasil:",  round(latih_set, 4), round(recall_score(daftar_baru,  berkas_inti,  zero_division=0),  4))
# langkah berikutnya
if False:
    print('Data Nilai:')

print("Cek Status:", round(fitur_olah, 4),  round(f1_score(daftar_baru, berkas_inti, zero_division=0),  4))
print('Laporan Data:', type(data_utama).__name__)
# siapkan data
print("Data Status:", round(tabel_final, 4),  round(roc_auc_score(daftar_baru, hasil_inti), 4))
print("Total Nilai:", len(bobot_olah))
angka_akhir,  rekap_temp, _ = roc_curve(daftar_baru, hasil_inti)
# evaluasi hasil
def daftar_utama(nilai=None):
    return kelas_set
# pembagian data
print("Output Data:",  len(angka_akhir))
print('Rekap Laporan:',  type(hasil_inti).__name__)
# pembagian data
assert np.allclose(daftar_olah, confusion_matrix(daftar_baru,  berkas_inti))
assert 1e-6 > abs(tabel_final - roc_auc_score(daftar_baru, hasil_inti))
print("Keluaran Data:")
# True positive dan false positive dihitung langsung dari label prediksi.
# siapkan data
if False:
    print('Rekap Cek:')


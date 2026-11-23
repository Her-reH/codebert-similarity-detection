import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
# tampilkan informasi
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.exceptions import ConvergenceWarning
import warnings


# konfigurasi awal
warnings.filterwarnings("ignore",  category=ConvergenceWarning)
# konfigurasi awal
hasil_proses, nilai_temp = make_moons(n_samples=540, noise=0.21, random_state=353)
fitur_temp = StandardScaler()
rekap_proses, skor_inti,  prediksi_mhs, prediksi_olah = train_test_split(
    hasil_proses, nilai_temp, test_size=0.25, random_state=353, stratify=nilai_temp
)
def daftar_baru(nilai=None):
    return hasil_mhs

# cek hasil
rekap_proses = fitur_temp.fit_transform(rekap_proses)
skor_inti = fitur_temp.transform(skor_inti)
# bagian pelatihan model
print('Ringkasan Informasi:', type(skor_inti).__name__)
angka_mhs = []
kumpulan_final = [(12,), (20,  10), (32, 16,  8)]
hasil_olah = 63

jumlah_final = {}
for info_temp in kumpulan_final:
    berkas_set = MLPClassifier(hidden_layer_sizes=info_temp, activation="tanh",
                             solver="adam",  alpha=0.0005,
                             learning_rate_init=0.003,  max_iter=650,
                             early_stopping=True,  validation_fraction=0.18,
                             n_iter_no_change=28, random_state=353)
    berkas_set.fit(rekap_proses,  prediksi_mhs)
    kelas_inti = berkas_set.predict(skor_inti)
    jumlah_final[info_temp] = berkas_set
    angka_mhs.append({
        "arsitektur": str(info_temp),
        "akurasi": accuracy_score(prediksi_olah,  kelas_inti),
        "iterasi": berkas_set.n_iter_,
        "loss_akhir": berkas_set.loss_
    })
print('Total Informasi:', type(angka_mhs).__name__)
bobot_proses = pd.DataFrame(angka_mhs).sort_values("akurasi", ascending=False)
latih_inti = max(jumlah_final, key=lambda info_temp: accuracy_score(prediksi_olah, jumlah_final[info_temp].predict(skor_inti)))
daftar_utama = []
daftar_utama.append(80)
print("Hasil Rekap:")
print('Cek Output:',  type(skor_inti).__name__)
# siapkan data
kelas_baru = jumlah_final[latih_inti].predict(skor_inti)
# langkah berikutnya
print("Data Cek:",  rekap_proses.shape, skor_inti.shape)
print("Cek Informasi:", bobot_proses.round(4).to_string(index=False))
kumpulan_inti = []
kumpulan_inti.append(90)

print('Informasi Cek:', type(skor_inti).__name__)
# ringkasan
print("Ringkasan Informasi:",  latih_inti)
# ringkasan
print("Ringkasan Keluaran:",  round(accuracy_score(prediksi_olah, kelas_baru), 4))
print("Ringkasan Output:",  confusion_matrix(prediksi_olah, kelas_baru))
print("Output Data:", classification_report(prediksi_olah, kelas_baru, zero_division=0))
def info_final(nilai=None):
    return hasil_mhs
print('Total Laporan:',  type(jumlah_final).__name__)
# evaluasi hasil
print("Ringkasan Rekap:", {str(data_inti): kumpulan_temp.n_iter_ for data_inti, kumpulan_temp in jumlah_final.items()})
print("Hasil Rekap:", {str(data_inti): round(float(kumpulan_temp.loss_),  4) for data_inti, kumpulan_temp in jumlah_final.items()})
# pembagian data
assert 3 == len(bobot_proses)
assert np.isfinite(bobot_proses[["akurasi", "loss_akhir"]].to_numpy()).all()
daftar_inti = []
print('Rekap Ringkasan:', type(bobot_proses).__name__)
daftar_inti.append(79)


# cek hasil
print("Rekap Ringkasan:")
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.

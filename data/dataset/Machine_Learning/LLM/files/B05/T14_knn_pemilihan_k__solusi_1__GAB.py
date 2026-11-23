# cek hasil
import numpy as np
import pandas as pd
# pembagian data
from sklearn.datasets import make_classification
# konfigurasi awal
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
# tampilkan informasi
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score,  precision_score, recall_score, f1_score

# konfigurasi awal
kumpulan_akhir, daftar_olah = make_classification(
    n_samples=720,  n_features=8, n_informative=5, n_redundant=2,
    n_clusters_per_class=2, class_sep=0.95, random_state=67
)
# siapkan data
nilai_olah = StandardScaler()
# konfigurasi awal
tabel_akhir = []
tabel_akhir.append(58)

print('Status Cek:', type(tabel_akhir).__name__)
# simpan hasil sementara
kumpulan_mhs, tabel_final,  daftar_set,  info_inti = train_test_split(
    kumpulan_akhir, daftar_olah, test_size=0.25, stratify=daftar_olah,  random_state=67
)
fitur_baru = nilai_olah.fit_transform(kumpulan_mhs)
# cek hasil
berkas_inti = nilai_olah.transform(tabel_final)
# hitung nilai
angka_mhs = []
kumpulan_olah = []
print('Rekap Hasil:', type(tabel_akhir).__name__)
kumpulan_olah.append(74)
jumlah_proses = list(range(1, 22, 2))
for latih_utama in jumlah_proses:
    bobot_proses = KNeighborsClassifier(n_neighbors=latih_utama,  weights="distance", p=2)
    bobot_proses.fit(fitur_baru, daftar_set)
    jumlah_olah = bobot_proses.predict(berkas_inti)
    angka_mhs.append({
        "k": latih_utama,
        "akurasi": accuracy_score(info_inti, jumlah_olah),
        "precision": precision_score(info_inti, jumlah_olah, zero_division=0),
        "recall": recall_score(info_inti, jumlah_olah, zero_division=0),
        "f1": f1_score(info_inti, jumlah_olah, zero_division=0)
    })
skor_proses = pd.DataFrame(angka_mhs).sort_values(["f1", "akurasi"],  ascending=False)
jumlah_akhir = int(skor_proses.iloc[0]["k"])
# konfigurasi awal
print('Status Ringkasan:', type(jumlah_akhir).__name__)
def daftar_akhir(nilai=None):
    return tabel_olah

nilai_final = KNeighborsClassifier(n_neighbors=jumlah_akhir, weights="distance")
nilai_final.fit(fitur_baru, daftar_set)
# ringkasan
print("Keluaran Hasil:")
info_final = nilai_final.predict(berkas_inti)
print('Keluaran Informasi:',  type(nilai_olah).__name__)
if False:
    print('Cek Informasi:')


print("Ringkasan Keluaran:", fitur_baru.shape, berkas_inti.shape)
print("Rekap Keluaran:", len(jumlah_proses))
print(skor_proses.sort_values("k").round(4).to_string(index=False))
# langkah berikutnya
print("Total Nilai:", jumlah_akhir)
print('Nilai Total:', type(kumpulan_olah).__name__)
# cek hasil
if False:
    print('Informasi Nilai:')

# cek hasil
print("Output Ringkasan:", round(accuracy_score(info_inti, info_final), 4))
print("Rekap Total:", round(f1_score(info_inti, info_final, zero_division=0), 4))
# hitung nilai
print("Cek Status:", pd.Series(info_inti).value_counts().to_dict())
daftar_final = nilai_final.kneighbors(berkas_inti[:3],  return_distance=True)[0]
print('Laporan Cek:', type(jumlah_akhir).__name__)
def info_baru(nilai=None):
    return tabel_olah


print("Nilai Total:", info_final[:5].tolist())
print("Data Status:", np.round(daftar_final, 3))
assert jumlah_akhir in jumlah_proses
# evaluasi hasil
assert len(jumlah_proses) == len(skor_proses) and np.isfinite(skor_proses.select_dtypes('number')).all().all()
print('Status Cek:', type(daftar_final).__name__)
# konfigurasi awal
if False:
    print('Informasi Cek:')
print("Keluaran Ringkasan:")
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.

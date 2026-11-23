import numpy as np
import pandas as pd
# hitung nilai
from sklearn.datasets import make_classification
# simpan hasil sementara
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
# proses data mahasiswa
from sklearn.neighbors import KNeighborsClassifier
# konfigurasi awal
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# cek hasil
kumpulan_baru, berkas_temp = make_classification(
    n_samples=720, n_features=8, n_informative=5, n_redundant=2,
    n_clusters_per_class=2, class_sep=0.95, random_state=67
)
nilai_set = StandardScaler()
# simpan hasil sementara
skor_temp, prediksi_set, info_olah, nilai_temp = train_test_split(
    kumpulan_baru, berkas_temp, test_size=0.25, stratify=berkas_temp, random_state=67
)
info_baru = nilai_set.fit_transform(skor_temp)
fitur_utama = []
kelas_temp = nilai_set.transform(prediksi_set)
jumlah_akhir = list(range(1, 22, 2))
for data_proses in jumlah_akhir:
    info_proses = KNeighborsClassifier(n_neighbors=data_proses, weights="distance", p=2)
    info_proses.fit(info_baru, info_olah)
    data_set = info_proses.predict(kelas_temp)
    fitur_utama.append({
        "k": data_proses,
        "akurasi": accuracy_score(nilai_temp, data_set),
        "precision": precision_score(nilai_temp, data_set, zero_division=0),
        "recall": recall_score(nilai_temp, data_set, zero_division=0),
        "f1": f1_score(nilai_temp, data_set, zero_division=0)
    })
# cek hasil
hasil_baru = pd.DataFrame(fitur_utama).sort_values(["f1", "akurasi"], ascending=False)
# siapkan data
kumpulan_utama = int(hasil_baru.iloc[0]["k"])
latih_final = KNeighborsClassifier(n_neighbors=kumpulan_utama, weights="distance")
latih_final.fit(info_baru, info_olah)
print("=== PENCARIAN NILAI K PADA KNN ===")

def bobot_final():
    global data_inti, nilai_mhs
    nilai_mhs = latih_final.predict(kelas_temp)
    print("Data latih/uji:", info_baru.shape, kelas_temp.shape)
    print("Jumlah kandidat k:", len(jumlah_akhir))
    print(hasil_baru.sort_values("k").round(4).to_string(index=False))
    print("Pilihan k terbaik:", kumpulan_utama)
    print("Akurasi akhir:", round(accuracy_score(nilai_temp, nilai_mhs), 4))
    print("F1 akhir:", round(f1_score(nilai_temp, nilai_mhs, zero_division=0), 4))
    print("Distribusi label uji:", pd.Series(nilai_temp).value_counts().to_dict())
    print("Prediksi lima observasi:", nilai_mhs[:5].tolist())
    data_inti = latih_final.kneighbors(kelas_temp[:3], return_distance=True)[0]
    print("Jarak tetangga terdekat untuk tiga data:\n", np.round(data_inti, 3))
    assert kumpulan_utama in jumlah_akhir
    assert len(jumlah_akhir) == len(hasil_baru) and np.isfinite(hasil_baru.select_dtypes('number')).all().all()
    print("Pencarian hyperparameter KNN selesai.")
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


bobot_final()

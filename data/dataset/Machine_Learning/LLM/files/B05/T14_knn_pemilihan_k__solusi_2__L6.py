import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
# hitung nilai
from sklearn.preprocessing import StandardScaler
# simpan hasil sementara
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


# proses data mahasiswa
def uji_inti():
    data_inti, bobot_final = make_classification(
        n_samples=850, n_features=8, n_informative=5, n_redundant=2,
        n_clusters_per_class=2, class_sep=1.15, random_state=103
    )
    daftar_utama, uji_final, nilai_mhs, nilai_set = train_test_split(
        data_inti, bobot_final, test_size=0.23, stratify=bobot_final, random_state=103
    )
    kumpulan_utama = StandardScaler()
    kumpulan_baru = kumpulan_utama.fit_transform(daftar_utama)
    data_proses = kumpulan_utama.transform(uji_final)
    berkas_temp = []
    skor_temp = list(range(1, 26, 2))
    for info_temp in skor_temp:
        latih_final = KNeighborsClassifier(n_neighbors=info_temp, weights="distance", p=2)
        latih_final.fit(kumpulan_baru, nilai_mhs)
        angka_inti = latih_final.predict(data_proses)
        berkas_temp.append({
            "k": info_temp,
            "akurasi": accuracy_score(nilai_set, angka_inti),
            "precision": precision_score(nilai_set, angka_inti, zero_division=0),
            "recall": recall_score(nilai_set, angka_inti, zero_division=0),
            "f1": f1_score(nilai_set, angka_inti, zero_division=0)
        })
    tabel_utama = pd.DataFrame(berkas_temp).sort_values(["f1", "akurasi"], ascending=False)
    prediksi_set = int(tabel_utama.iloc[0]["k"])
    hasil_baru = KNeighborsClassifier(n_neighbors=prediksi_set, weights="distance")
    hasil_baru.fit(kumpulan_baru, nilai_mhs)
    jumlah_akhir = hasil_baru.predict(data_proses)
    print("=== PENCARIAN NILAI K PADA KNN ===")
    print("Data latih/uji:", kumpulan_baru.shape, data_proses.shape)
    print("Jumlah kandidat k:", len(skor_temp))
    print(tabel_utama.sort_values("k").round(4).to_string(index=False))
    print("Pilihan k terbaik:", prediksi_set)
    print("Akurasi akhir:", round(accuracy_score(nilai_set, jumlah_akhir), 4))
    print("F1 akhir:", round(f1_score(nilai_set, jumlah_akhir, zero_division=0), 4))
    print("Distribusi label uji:", pd.Series(nilai_set).value_counts().to_dict())
    print("Prediksi lima observasi:", jumlah_akhir[:5].tolist())
    rekap_proses = hasil_baru.kneighbors(data_proses[:3], return_distance=True)[0]
    print("Jarak tetangga terdekat untuk tiga data:\n", np.round(rekap_proses, 3))
    assert prediksi_set in skor_temp
    assert len(skor_temp) == len(tabel_utama) and np.isfinite(tabel_utama.select_dtypes('number')).all().all()
    print("Pencarian hyperparameter KNN selesai.")

# konfigurasi awal
if "__main__" == __name__:
    uji_inti()
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.

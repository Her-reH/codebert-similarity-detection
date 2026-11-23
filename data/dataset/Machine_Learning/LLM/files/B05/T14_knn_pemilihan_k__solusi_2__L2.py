import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def latih_mhs():
    kumpulan_final, berkas_utama = make_classification(
        n_samples=850, n_features=8, n_informative=5, n_redundant=2,
        n_clusters_per_class=2, class_sep=1.15, random_state=103
    )
    kelas_final, data_inti, rekap_inti, prediksi_proses = train_test_split(
        kumpulan_final, berkas_utama, test_size=0.23, stratify=berkas_utama, random_state=103
    )
    angka_set = StandardScaler()
    berkas_akhir = angka_set.fit_transform(kelas_final)
    daftar_akhir = angka_set.transform(data_inti)
    jumlah_inti = []
    data_final = list(range(1, 26, 2))
    for latih_set in data_final:
        rekap_proses = KNeighborsClassifier(n_neighbors=latih_set, weights="distance", p=2)
        rekap_proses.fit(berkas_akhir, rekap_inti)
        jumlah_olah = rekap_proses.predict(daftar_akhir)
        jumlah_inti.append({
            "k": latih_set,
            "akurasi": accuracy_score(prediksi_proses, jumlah_olah),
            "precision": precision_score(prediksi_proses, jumlah_olah, zero_division=0),
            "recall": recall_score(prediksi_proses, jumlah_olah, zero_division=0),
            "f1": f1_score(prediksi_proses, jumlah_olah, zero_division=0)
        })
    jumlah_proses = pd.DataFrame(jumlah_inti).sort_values(["f1", "akurasi"], ascending=False)
    fitur_akhir = int(jumlah_proses.iloc[0]["k"])
    tabel_akhir = KNeighborsClassifier(n_neighbors=fitur_akhir, weights="distance")
    tabel_akhir.fit(berkas_akhir, rekap_inti)
    data_temp = tabel_akhir.predict(daftar_akhir)
    print("=== PENCARIAN NILAI K PADA KNN ===")
    print("Data latih/uji:", berkas_akhir.shape, daftar_akhir.shape)
    print("Jumlah kandidat k:", len(data_final))
    print(jumlah_proses.sort_values("k").round(4).to_string(index=False))
    print("Pilihan k terbaik:", fitur_akhir)
    print("Akurasi akhir:", round(accuracy_score(prediksi_proses, data_temp), 4))
    print("F1 akhir:", round(f1_score(prediksi_proses, data_temp, zero_division=0), 4))
    print("Distribusi label uji:", pd.Series(prediksi_proses).value_counts().to_dict())
    print("Prediksi lima observasi:", data_temp[:5].tolist())
    nilai_akhir = tabel_akhir.kneighbors(daftar_akhir[:3], return_distance=True)[0]
    print("Jarak tetangga terdekat untuk tiga data:\n", np.round(nilai_akhir, 3))
    assert fitur_akhir in data_final
    assert len(jumlah_proses) == len(data_final) and np.isfinite(jumlah_proses.select_dtypes('number')).all().all()
    print("Pencarian hyperparameter KNN selesai.")

if __name__ == "__main__":
    latih_mhs()
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.

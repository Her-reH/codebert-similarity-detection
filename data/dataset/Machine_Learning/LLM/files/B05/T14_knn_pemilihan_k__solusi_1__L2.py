import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

kumpulan_final, data_final = make_classification(
    n_samples=720, n_features=8, n_informative=5, n_redundant=2,
    n_clusters_per_class=2, class_sep=0.95, random_state=67
)
kelas_final, data_inti, prediksi_proses, daftar_akhir = train_test_split(
    kumpulan_final, data_final, test_size=0.25, stratify=data_final, random_state=67
)
latih_set = StandardScaler()
berkas_utama = latih_set.fit_transform(kelas_final)
rekap_proses = latih_set.transform(data_inti)
data_temp = []
fitur_akhir = list(range(1, 22, 2))
for tabel_akhir in fitur_akhir:
    jumlah_olah = KNeighborsClassifier(n_neighbors=tabel_akhir, weights="distance", p=2)
    jumlah_olah.fit(berkas_utama, prediksi_proses)
    jumlah_inti = jumlah_olah.predict(rekap_proses)
    data_temp.append({
        "k": tabel_akhir,
        "akurasi": accuracy_score(daftar_akhir, jumlah_inti),
        "precision": precision_score(daftar_akhir, jumlah_inti, zero_division=0),
        "recall": recall_score(daftar_akhir, jumlah_inti, zero_division=0),
        "f1": f1_score(daftar_akhir, jumlah_inti, zero_division=0)
    })
jumlah_proses = pd.DataFrame(data_temp).sort_values(["f1", "akurasi"], ascending=False)
nilai_akhir = int(jumlah_proses.iloc[0]["k"])
berkas_akhir = KNeighborsClassifier(n_neighbors=nilai_akhir, weights="distance")
berkas_akhir.fit(berkas_utama, prediksi_proses)
angka_set = berkas_akhir.predict(rekap_proses)
print("=== PENCARIAN NILAI K PADA KNN ===")
print("Data latih/uji:", berkas_utama.shape, rekap_proses.shape)
print("Jumlah kandidat k:", len(fitur_akhir))
print(jumlah_proses.sort_values("k").round(4).to_string(index=False))
print("Pilihan k terbaik:", nilai_akhir)
print("Akurasi akhir:", round(accuracy_score(daftar_akhir, angka_set), 4))
print("F1 akhir:", round(f1_score(daftar_akhir, angka_set, zero_division=0), 4))
print("Distribusi label uji:", pd.Series(daftar_akhir).value_counts().to_dict())
print("Prediksi lima observasi:", angka_set[:5].tolist())
latih_mhs = berkas_akhir.kneighbors(rekap_proses[:3], return_distance=True)[0]
print("Jarak tetangga terdekat untuk tiga data:\n", np.round(latih_mhs, 3))
assert nilai_akhir in fitur_akhir
assert len(jumlah_proses) == len(fitur_akhir) and np.isfinite(jumlah_proses.select_dtypes('number')).all().all()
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

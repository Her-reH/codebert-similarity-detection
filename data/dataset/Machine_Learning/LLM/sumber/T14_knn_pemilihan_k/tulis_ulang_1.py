import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

olah_03, olah_08 = make_classification(
    n_samples=720, n_features=8, n_informative=5, n_redundant=2,
    n_clusters_per_class=2, class_sep=0.95, random_state=67
)
olah_02, olah_01, olah_19, olah_18 = train_test_split(
    olah_03, olah_08, test_size=0.25, stratify=olah_08, random_state=67
)
olah_12 = StandardScaler()
olah_09 = olah_12.fit_transform(olah_02)
olah_17 = olah_12.transform(olah_01)
olah_14 = []
olah_07 = list(range(1, 22, 2))
for olah_11 in olah_07:
    olah_16 = KNeighborsClassifier(n_neighbors=olah_11, weights="distance", p=2)
    olah_16.fit(olah_09, olah_19)
    olah_15 = olah_16.predict(olah_17)
    olah_14.append({
        "k": olah_11,
        "akurasi": accuracy_score(olah_18, olah_15),
        "precision": precision_score(olah_18, olah_15, zero_division=0),
        "recall": recall_score(olah_18, olah_15, zero_division=0),
        "f1": f1_score(olah_18, olah_15, zero_division=0)
    })
olah_04 = pd.DataFrame(olah_14).sort_values(["f1", "akurasi"], ascending=False)
olah_06 = int(olah_04.iloc[0]["k"])
olah_10 = KNeighborsClassifier(n_neighbors=olah_06, weights="distance")
olah_10.fit(olah_09, olah_19)
olah_13 = olah_10.predict(olah_17)
print("=== REKAP PENENTUAN K KNN ===")
print("Data latih/uji:", olah_09.shape, olah_17.shape)
print("Jumlah kandidat k:", len(olah_07))
print(olah_04.sort_values("k").round(4).to_string(index=False))
print("Pilihan k terbaik:", olah_06)
print("Akurasi akhir:", round(accuracy_score(olah_18, olah_13), 4))
print("F1 akhir:", round(f1_score(olah_18, olah_13, zero_division=0), 4))
print("Distribusi label uji:", pd.Series(olah_18).value_counts().to_dict())
print("Prediksi lima observasi:", olah_13[:5].tolist())
olah_05 = olah_10.kneighbors(olah_17[:3], return_distance=True)[0]
print("Jarak tetangga terdekat untuk tiga data:\n", np.round(olah_05, 3))
assert olah_06 in olah_07
assert len(olah_04) == len(olah_07) and np.isfinite(olah_04.select_dtypes('number')).all().all()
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

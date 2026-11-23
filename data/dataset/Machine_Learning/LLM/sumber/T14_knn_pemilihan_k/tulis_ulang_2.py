import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def susun_05():
    susun_03, susun_09 = make_classification(
        n_samples=850, n_features=8, n_informative=5, n_redundant=2,
        n_clusters_per_class=2, class_sep=1.15, random_state=103
    )
    susun_02, susun_01, susun_20, susun_19 = train_test_split(
        susun_03, susun_09, test_size=0.23, stratify=susun_09, random_state=103
    )
    susun_13 = StandardScaler()
    susun_10 = susun_13.fit_transform(susun_02)
    susun_18 = susun_13.transform(susun_01)
    susun_15 = []
    susun_08 = list(range(1, 26, 2))
    for susun_12 in susun_08:
        susun_17 = KNeighborsClassifier(n_neighbors=susun_12, weights="distance", p=2)
        susun_17.fit(susun_10, susun_20)
        susun_16 = susun_17.predict(susun_18)
        susun_15.append({
            "k": susun_12,
            "akurasi": accuracy_score(susun_19, susun_16),
            "precision": precision_score(susun_19, susun_16, zero_division=0),
            "recall": recall_score(susun_19, susun_16, zero_division=0),
            "f1": f1_score(susun_19, susun_16, zero_division=0)
        })
    susun_04 = pd.DataFrame(susun_15).sort_values(["f1", "akurasi"], ascending=False)
    susun_07 = int(susun_04.iloc[0]["k"])
    susun_11 = KNeighborsClassifier(n_neighbors=susun_07, weights="distance")
    susun_11.fit(susun_10, susun_20)
    susun_14 = susun_11.predict(susun_18)
    print("=== REKAP PENENTUAN K KNN ===")
    print("Data latih/uji:", susun_10.shape, susun_18.shape)
    print("Jumlah kandidat k:", len(susun_08))
    print(susun_04.sort_values("k").round(4).to_string(index=False))
    print("Pilihan k terbaik:", susun_07)
    print("Akurasi akhir:", round(accuracy_score(susun_19, susun_14), 4))
    print("F1 akhir:", round(f1_score(susun_19, susun_14, zero_division=0), 4))
    print("Distribusi label uji:", pd.Series(susun_19).value_counts().to_dict())
    print("Prediksi lima observasi:", susun_14[:5].tolist())
    susun_06 = susun_11.kneighbors(susun_18[:3], return_distance=True)[0]
    print("Jarak tetangga terdekat untuk tiga data:\n", np.round(susun_06, 3))
    assert susun_07 in susun_08
    assert len(susun_04) == len(susun_08) and np.isfinite(susun_04.select_dtypes('number')).all().all()
    print("Pencarian hyperparameter KNN selesai.")

if __name__ == "__main__":
    susun_05()
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.

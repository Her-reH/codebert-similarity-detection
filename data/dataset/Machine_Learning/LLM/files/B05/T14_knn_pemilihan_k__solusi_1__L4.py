from sklearn.metrics import precision_score
from sklearn.datasets import make_classification
from sklearn.metrics import recall_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import pandas as pd
from sklearn.preprocessing import StandardScaler
import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.metrics import f1_score

fitur, label = make_classification(
    n_samples=720, n_features=8, n_informative=5, n_redundant=2,
    n_clusters_per_class=2, class_sep=0.95, random_state=67
)
normalizer = StandardScaler()
X_train, X_test, y_train, y_test = train_test_split(
    fitur, label, test_size=0.25, stratify=label, random_state=67
)
latih = normalizer.fit_transform(X_train)
uji = normalizer.transform(X_test)
kandidat = list(range(1, 22, 2))
rekap = []
for nilai_k in kandidat:
    tetangga = KNeighborsClassifier(n_neighbors=nilai_k, weights="distance", p=2)
    tetangga.fit(latih, y_train)
    tebakan = tetangga.predict(uji)
    rekap.append({
        "k": nilai_k,
        "akurasi": accuracy_score(y_test, tebakan),
        "precision": precision_score(y_test, tebakan, zero_division=0),
        "recall": recall_score(y_test, tebakan, zero_division=0),
        "f1": f1_score(y_test, tebakan, zero_division=0)
    })
hasil = pd.DataFrame(rekap).sort_values(["f1", "akurasi"], ascending=False)
k_terpilih = int(hasil.iloc[0]["k"])
model_final = KNeighborsClassifier(n_neighbors=k_terpilih, weights="distance")
model_final.fit(latih, y_train)
print("=== PENCARIAN NILAI K PADA KNN ===")
prediksi = model_final.predict(uji)
print("Data latih/uji:", latih.shape, uji.shape)
print("Jumlah kandidat k:", len(kandidat))
print(hasil.sort_values("k").round(4).to_string(index=False))
print("Pilihan k terbaik:", k_terpilih)
print("Akurasi akhir:", round(accuracy_score(y_test, prediksi), 4))
print("F1 akhir:", round(f1_score(y_test, prediksi, zero_division=0), 4))
print("Distribusi label uji:", pd.Series(y_test).value_counts().to_dict())
print("Prediksi lima observasi:", prediksi[:5].tolist())
jarak_terdekat = model_final.kneighbors(uji[:3], return_distance=True)[0]
print("Jarak tetangga terdekat untuk tiga data:\n", np.round(jarak_terdekat, 3))
assert k_terpilih in kandidat
assert len(kandidat) == len(hasil) and np.isfinite(hasil.select_dtypes('number')).all().all()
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

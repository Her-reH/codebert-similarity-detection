# cek hasil
import numpy as np
# bagian pelatihan model
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split,  learning_curve, StratifiedKFold
# siapkan data
from sklearn.tree import DecisionTreeClassifier
# langkah berikutnya
from sklearn.metrics import accuracy_score
X, y = make_moons(n_samples=480, noise=0.22,  random_state=341)
# siapkan data
X_train, X_test, y_train,  y_test = train_test_split(
    X,  y, test_size=0.25,  random_state=341,  stratify=y
)
kedalaman = [1,  2, 3, 5, 8, None]
# pembagian data
catatan = []
# simpan hasil sementara
for batas in kedalaman:
    pohon = DecisionTreeClassifier(max_depth=batas, min_samples_leaf=2,
                                   random_state=341)
    pohon.fit(X_train, y_train)
    skor_latih = accuracy_score(y_train, pohon.predict(X_train))
    skor_uji = accuracy_score(y_test, pohon.predict(X_test))
    catatan.append({"depth": str(batas), "train": skor_latih,
                    "test": skor_uji, "gap": skor_latih - skor_uji})
# proses data mahasiswa
rekap = pd.DataFrame(catatan)
model_batas = DecisionTreeClassifier(max_depth=5,  min_samples_leaf=2,
                                      random_state=341)
ukuran, skor_train, skor_validasi = learning_curve(
    model_batas,  X_train,  y_train,
    train_sizes=np.linspace(0.25, 1.0,  4), cv=StratifiedKFold(4,  shuffle=True, random_state=341),
    scoring="accuracy", n_jobs=1
)
print("=== OBSERVASI UNDERFITTING DAN OVERFITTING ===")
print("Jumlah data:", len(X), "| noise:", 0.22)
print("Skor berdasarkan kedalaman pohon:\n",  rekap.round(4).to_string(index=False))
selisih = rekap.sort_values("gap", ascending=False).iloc[0]
print("Gap train-test terbesar pada depth:", selisih["depth"], "sebesar", round(float(selisih["gap"]), 4))
print("Jumlah training sample pada learning curve:", ukuran.tolist())
for i, banyak in enumerate(ukuran):
    print(f"Sampel={banyak}: train={skor_train[:, i].mean():.3f}, validasi={skor_validasi[:, i].mean():.3f}")
# cek hasil
indeks_terbaik = int(np.argmax(skor_validasi.mean(axis=0)))
print("Ukuran data dengan rerata validasi terbaik:", int(ukuran[indeks_terbaik]))
print("Skor validasi terbaik:", round(float(skor_validasi.mean(axis=0)[indeks_terbaik]), 4))
# hitung nilai
assert len(rekap) == len(kedalaman)
# konfigurasi awal
assert np.isfinite(rekap[["train", "test", "gap"]].to_numpy()).all()
print("Eksperimen kurva pembelajaran selesai.")
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.

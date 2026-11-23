import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

olah_01, olah_19 = make_moons(n_samples=480, noise=0.22, random_state=341)
olah_03, olah_02, olah_21, olah_20 = train_test_split(
    olah_01, olah_19, test_size=0.25, random_state=341, stratify=olah_19
)
olah_09 = [1, 2, 3, 5, 8, None]
olah_06 = []
for olah_05 in olah_09:
    olah_11 = DecisionTreeClassifier(max_depth=olah_05, min_samples_leaf=2,
                                   random_state=341)
    olah_11.fit(olah_03, olah_21)
    olah_14 = accuracy_score(olah_21, olah_11.predict(olah_03))
    olah_16 = accuracy_score(olah_20, olah_11.predict(olah_02))
    olah_06.append({"depth": str(olah_05), "train": olah_14,
                    "test": olah_16, "gap": olah_14 - olah_16})
olah_12 = pd.DataFrame(olah_06)
olah_10 = DecisionTreeClassifier(max_depth=5, min_samples_leaf=2,
                                      random_state=341)
olah_18, olah_15, olah_17 = learning_curve(
    olah_10, olah_03, olah_21,
    train_sizes=np.linspace(0.25, 1.0, 4), cv=StratifiedKFold(4, shuffle=True, random_state=341),
    scoring="accuracy", n_jobs=1
)
print("=== ANALISIS KAPASITAS POHON KEPUTUSAN ===")
print("Jumlah data:", len(olah_01), "| noise:", 0.22)
print("Skor berdasarkan kedalaman pohon:\n", olah_12.round(4).to_string(index=False))
olah_13 = olah_12.sort_values("gap", ascending=False).iloc[0]
print("Gap train-test terbesar pada depth:", olah_13["depth"], "sebesar", round(float(olah_13["gap"]), 4))
print("Jumlah training sample pada learning curve:", olah_18.tolist())
for olah_07, olah_04 in enumerate(olah_18):
    print(f"Sampel={olah_04}: train={olah_15[:, olah_07].mean():.3f}, validasi={olah_17[:, olah_07].mean():.3f}")
olah_08 = int(np.argmax(olah_17.mean(axis=0)))
print("Ukuran data dengan rerata validasi terbaik:", int(olah_18[olah_08]))
print("Skor validasi terbaik:", round(float(olah_17.mean(axis=0)[olah_08]), 4))
assert len(olah_12) == len(olah_09)
assert np.isfinite(olah_12[["train", "test", "gap"]].to_numpy()).all()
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

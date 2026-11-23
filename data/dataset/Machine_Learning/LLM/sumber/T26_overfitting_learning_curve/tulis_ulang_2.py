import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


def susun_09():
    susun_01, susun_20 = make_moons(n_samples=560, noise=0.27, random_state=379)
    susun_03, susun_02, susun_22, susun_21 = train_test_split(
        susun_01, susun_20, test_size=0.22, random_state=379, stratify=susun_20
    )
    susun_10 = [1, 2, 3, 5, 8, None]
    susun_06 = []
    for susun_05 in susun_10:
        susun_12 = DecisionTreeClassifier(max_depth=susun_05, min_samples_leaf=3,
                                       random_state=379)
        susun_12.fit(susun_03, susun_22)
        susun_15 = accuracy_score(susun_22, susun_12.predict(susun_03))
        susun_17 = accuracy_score(susun_21, susun_12.predict(susun_02))
        susun_06.append({"depth": str(susun_05), "train": susun_15,
                        "test": susun_17, "gap": susun_15 - susun_17})
    susun_13 = pd.DataFrame(susun_06)
    susun_11 = DecisionTreeClassifier(max_depth=5, min_samples_leaf=3,
                                          random_state=379)
    susun_19, susun_16, susun_18 = learning_curve(
        susun_11, susun_03, susun_22,
        train_sizes=np.linspace(0.25, 1.0, 4), cv=StratifiedKFold(4, shuffle=True, random_state=379),
        scoring="accuracy", n_jobs=1
    )
    print("=== ANALISIS KAPASITAS POHON KEPUTUSAN ===")
    print("Jumlah data:", len(susun_01), "| noise:", 0.27)
    print("Skor berdasarkan kedalaman pohon:\n", susun_13.round(4).to_string(index=False))
    susun_14 = susun_13.sort_values("gap", ascending=False).iloc[0]
    print("Gap train-test terbesar pada depth:", susun_14["depth"], "sebesar", round(float(susun_14["gap"]), 4))
    print("Jumlah training sample pada learning curve:", susun_19.tolist())
    for susun_07, susun_04 in enumerate(susun_19):
        print(f"Sampel={susun_04}: train={susun_16[:, susun_07].mean():.3f}, validasi={susun_18[:, susun_07].mean():.3f}")
    susun_08 = int(np.argmax(susun_18.mean(axis=0)))
    print("Ukuran data dengan rerata validasi terbaik:", int(susun_19[susun_08]))
    print("Skor validasi terbaik:", round(float(susun_18.mean(axis=0)[susun_08]), 4))
    assert len(susun_13) == len(susun_10)
    assert np.isfinite(susun_13[["train", "test", "gap"]].to_numpy()).all()
    print("Eksperimen kurva pembelajaran selesai.")

if __name__ == "__main__":
    susun_09()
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

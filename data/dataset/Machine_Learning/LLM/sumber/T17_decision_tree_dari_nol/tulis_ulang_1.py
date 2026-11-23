import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

olah_03, olah_37 = make_classification(n_samples=520, n_features=5, n_informative=4,
                           n_redundant=0, class_sep=0.95, random_state=83)
olah_05, olah_04, olah_39, olah_38 = train_test_split(
    olah_03, olah_37, test_size=0.25, stratify=olah_37, random_state=83
)
olah_02 = "gini"
olah_01 = 3


def olah_20(olah_21, olah_25):
    if len(olah_21) == 0:
        return 0.0
    olah_06, olah_13 = np.unique(olah_21, return_counts=True)
    olah_27 = olah_13 / olah_13.sum()
    if olah_25 == "gini":
        return float(1 - np.sum(olah_27 ** 2))
    olah_27 = olah_27[olah_27 > 0]
    return float(-np.sum(olah_27 * np.log2(olah_27)))


def olah_17(olah_24, olah_34, olah_25):
    olah_28 = olah_20(olah_34, olah_25)
    olah_10, olah_09, olah_08 = 0.0, None, None
    for olah_12 in range(olah_24.shape[1]):
        olah_35 = np.unique(olah_24[:, olah_12])
        olah_15 = (olah_35[:-1] + olah_35[1:]) / 2
        for olah_14 in olah_15:
            olah_22 = olah_24[:, olah_12] <= olah_14
            olah_32 = ~olah_22
            if olah_22.sum() < 2 or olah_32.sum() < 2:
                continue
            olah_36 = (olah_22.mean() * olah_20(olah_34[olah_22], olah_25) +
                        olah_32.mean() * olah_20(olah_34[olah_32], olah_25))
            olah_18 = olah_28 - olah_36
            if olah_18 > olah_10:
                olah_10, olah_09, olah_08 = olah_18, olah_12, float(olah_14)
    return olah_09, olah_08, olah_10


def olah_23(olah_21):
    olah_35, olah_13 = np.unique(olah_21, return_counts=True)
    return int(olah_35[np.argmax(olah_13)])


def olah_19(olah_24, olah_34, olah_16=0):
    if len(np.unique(olah_34)) == 1 or olah_16 >= olah_01 or len(olah_34) < 6:
        return {"leaf": olah_23(olah_34)}
    olah_12, olah_14, olah_18 = olah_17(olah_24, olah_34, olah_02)
    if olah_12 is None or olah_18 < 1e-8:
        return {"leaf": olah_23(olah_34)}
    olah_22 = olah_24[:, olah_12] <= olah_14
    return {"feature": olah_12, "cut": olah_14, "gain": olah_18,
            "left": olah_19(olah_24[olah_22], olah_34[olah_22], olah_16 + 1),
            "right": olah_19(olah_24[~olah_22], olah_34[~olah_22], olah_16 + 1)}


def olah_30(olah_33, olah_26):
    if "leaf" in olah_26:
        return olah_26["leaf"]
    olah_11 = "left" if olah_33[olah_26["feature"]] <= olah_26["cut"] else "right"
    return olah_30(olah_33, olah_26[olah_11])


olah_07 = olah_17(olah_05, olah_39, olah_02)
olah_29 = olah_19(olah_05, olah_39)
olah_31 = np.array([olah_30(olah_33, olah_29) for olah_33 in olah_04])
print("=== POHON KEPUTUSAN VERSI MANUAL ===")
print("Kriteria impurity:", olah_02)
print("Gini kelas latih:", round(olah_20(olah_39, "gini"), 4))
print("Entropy kelas latih:", round(olah_20(olah_39, "entropy"), 4))
print("Fitur split akar:", olah_07[0], "| ambang:", round(olah_07[1], 4) if olah_07[1] is not None else None)
print("Information gain akar:", round(olah_07[2], 5))
print("Akurasi pohon manual:", round(accuracy_score(olah_38, olah_31), 4))
print("Confusion matrix:\n", confusion_matrix(olah_38, olah_31))
print("Prediksi beberapa baris:", olah_31[:10].tolist())
print("Label sebenarnya:", olah_38[:10].tolist())
assert len(olah_31) == len(olah_38)
assert set(np.unique(olah_31)).issubset({0, 1})
print("Pembangunan pohon manual selesai.")

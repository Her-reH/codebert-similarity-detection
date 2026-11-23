import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix


def susun_21():
    susun_03, susun_38 = make_classification(n_samples=610, n_features=5, n_informative=4,
                               n_redundant=0, class_sep=1.1, random_state=127)
    susun_05, susun_04, susun_40, susun_39 = train_test_split(
        susun_03, susun_38, test_size=0.23, stratify=susun_38, random_state=127
    )
    susun_02 = "entropy"
    susun_01 = 4


    def susun_20(susun_22, susun_26):
        if len(susun_22) == 0:
            return 0.0
        susun_06, susun_13 = np.unique(susun_22, return_counts=True)
        susun_28 = susun_13 / susun_13.sum()
        if susun_26 == "gini":
            return float(1 - np.sum(susun_28 ** 2))
        susun_28 = susun_28[susun_28 > 0]
        return float(-np.sum(susun_28 * np.log2(susun_28)))


    def susun_17(susun_25, susun_35, susun_26):
        susun_29 = susun_20(susun_35, susun_26)
        susun_10, susun_09, susun_08 = 0.0, None, None
        for susun_12 in range(susun_25.shape[1]):
            susun_36 = np.unique(susun_25[:, susun_12])
            susun_15 = (susun_36[:-1] + susun_36[1:]) / 2
            for susun_14 in susun_15:
                susun_23 = susun_25[:, susun_12] <= susun_14
                susun_33 = ~susun_23
                if susun_23.sum() < 2 or susun_33.sum() < 2:
                    continue
                susun_37 = (susun_23.mean() * susun_20(susun_35[susun_23], susun_26) +
                            susun_33.mean() * susun_20(susun_35[susun_33], susun_26))
                susun_18 = susun_29 - susun_37
                if susun_18 > susun_10:
                    susun_10, susun_09, susun_08 = susun_18, susun_12, float(susun_14)
        return susun_09, susun_08, susun_10


    def susun_24(susun_22):
        susun_36, susun_13 = np.unique(susun_22, return_counts=True)
        return int(susun_36[np.argmax(susun_13)])


    def susun_19(susun_25, susun_35, susun_16=0):
        if len(np.unique(susun_35)) == 1 or susun_16 >= susun_01 or len(susun_35) < 6:
            return {"leaf": susun_24(susun_35)}
        susun_12, susun_14, susun_18 = susun_17(susun_25, susun_35, susun_02)
        if susun_12 is None or susun_18 < 1e-8:
            return {"leaf": susun_24(susun_35)}
        susun_23 = susun_25[:, susun_12] <= susun_14
        return {"feature": susun_12, "cut": susun_14, "gain": susun_18,
                "left": susun_19(susun_25[susun_23], susun_35[susun_23], susun_16 + 1),
                "right": susun_19(susun_25[~susun_23], susun_35[~susun_23], susun_16 + 1)}


    def susun_31(susun_34, susun_27):
        if "leaf" in susun_27:
            return susun_27["leaf"]
        susun_11 = "left" if susun_34[susun_27["feature"]] <= susun_27["cut"] else "right"
        return susun_31(susun_34, susun_27[susun_11])


    susun_07 = susun_17(susun_05, susun_40, susun_02)
    susun_30 = susun_19(susun_05, susun_40)
    susun_32 = np.array([susun_31(susun_34, susun_30) for susun_34 in susun_04])
    print("=== POHON KEPUTUSAN VERSI MANUAL ===")
    print("Kriteria impurity:", susun_02)
    print("Gini kelas latih:", round(susun_20(susun_40, "gini"), 4))
    print("Entropy kelas latih:", round(susun_20(susun_40, "entropy"), 4))
    print("Fitur split akar:", susun_07[0], "| ambang:", round(susun_07[1], 4) if susun_07[1] is not None else None)
    print("Information gain akar:", round(susun_07[2], 5))
    print("Akurasi pohon manual:", round(accuracy_score(susun_39, susun_32), 4))
    print("Confusion matrix:\n", confusion_matrix(susun_39, susun_32))
    print("Prediksi beberapa baris:", susun_32[:10].tolist())
    print("Label sebenarnya:", susun_39[:10].tolist())
    assert len(susun_32) == len(susun_39)
    assert set(np.unique(susun_32)).issubset({0, 1})
    print("Pembangunan pohon manual selesai.")

if __name__ == "__main__":
    susun_21()

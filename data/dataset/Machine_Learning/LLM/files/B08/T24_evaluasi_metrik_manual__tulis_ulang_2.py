import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score, roc_auc_score, roc_curve, accuracy_score)


def susun_18():
    susun_01, susun_38 = make_classification(n_samples=790, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.1, flip_y=0.045,
                               random_state=367)
    susun_03, susun_02, susun_40, susun_39 = train_test_split(
        susun_01, susun_38, test_size=0.22, random_state=367, stratify=susun_38
    )
    susun_23 = StandardScaler()
    susun_03 = susun_23.fit_transform(susun_03)
    susun_02 = susun_23.transform(susun_02)
    susun_21 = LogisticRegression(C=1.2, max_iter=1200)
    susun_21.fit(susun_03, susun_40)
    susun_29 = susun_21.predict_proba(susun_02)[:, 1]
    susun_25 = (susun_29 >= 0.5).astype(int)

    def susun_16(susun_05, susun_32):
        susun_34 = int(np.sum((susun_05 == 1) & (susun_32 == 1)))
        susun_33 = int(np.sum((susun_05 == 0) & (susun_32 == 0)))
        susun_12 = int(np.sum((susun_05 == 0) & (susun_32 == 1)))
        susun_11 = int(np.sum((susun_05 == 1) & (susun_32 == 0)))
        susun_26 = susun_34 / (susun_34 + susun_12) if susun_34 + susun_12 else 0.0
        susun_30 = susun_34 / (susun_34 + susun_11) if susun_34 + susun_11 else 0.0
        susun_10 = 2 * susun_26 * susun_30 / (susun_26 + susun_30) if susun_26 + susun_30 else 0.0
        return np.array([[susun_33, susun_12], [susun_11, susun_34]]), susun_26, susun_30, susun_10

    def susun_07(susun_05, susun_27):
        susun_06 = np.r_[np.inf, np.sort(np.unique(susun_27))[::-1], -np.inf]
        susun_13, susun_35 = [], []
        susun_24 = max(1, int(np.sum(susun_05 == 1)))
        susun_22 = max(1, int(np.sum(susun_05 == 0)))
        for susun_09 in susun_06:
            susun_31 = susun_27 >= susun_09
            susun_13.append(np.sum(susun_31 & (susun_05 == 0)) / susun_22)
            susun_35.append(np.sum(susun_31 & (susun_05 == 1)) / susun_24)
        susun_19 = sum((susun_13[susun_17] - susun_13[susun_17 - 1]) * (susun_35[susun_17] + susun_35[susun_17 - 1]) / 2
                    for susun_17 in range(1, len(susun_13)))
        return float(susun_19), np.asarray(susun_13), np.asarray(susun_35)

    susun_20, susun_26, susun_28, susun_10 = susun_16(susun_39, susun_25)
    susun_08, susun_14, susun_36 = susun_07(susun_39.to_numpy() if hasattr(susun_39, "to_numpy") else susun_39, susun_29)
    print("=== VERIFIKASI UKURAN KINERJA KLASIFIKASI ===")
    print("Akurasi:", round(accuracy_score(susun_39, susun_25), 4))
    print("Confusion matrix manual:\n", susun_20)
    print("Confusion matrix sklearn:\n", confusion_matrix(susun_39, susun_25))
    print("Precision manual / sklearn:", round(susun_26, 4), round(precision_score(susun_39, susun_25, zero_division=0), 4))
    print("Recall manual / sklearn:", round(susun_28, 4), round(recall_score(susun_39, susun_25, zero_division=0), 4))
    print("F1 manual / sklearn:", round(susun_10, 4), round(f1_score(susun_39, susun_25, zero_division=0), 4))
    print("AUC manual / sklearn:", round(susun_08, 4), round(roc_auc_score(susun_39, susun_29), 4))
    susun_15, susun_37, susun_04 = roc_curve(susun_39, susun_29)
    print("Jumlah titik ROC manual:", len(susun_14))
    print("Jumlah titik ROC sklearn:", len(susun_15))
    assert np.allclose(susun_20, confusion_matrix(susun_39, susun_25))
    assert abs(susun_08 - roc_auc_score(susun_39, susun_29)) < 1e-6
    print("Pencocokan metrik manual selesai.")

if __name__ == "__main__":
    susun_18()

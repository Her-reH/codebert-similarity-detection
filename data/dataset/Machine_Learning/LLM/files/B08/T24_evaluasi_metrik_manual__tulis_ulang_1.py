import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score, roc_auc_score, roc_curve, accuracy_score)

olah_01, olah_37 = make_classification(n_samples=680, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=0.9, flip_y=0.045,
                           random_state=331)
olah_03, olah_02, olah_39, olah_38 = train_test_split(
    olah_01, olah_37, test_size=0.25, random_state=331, stratify=olah_37
)
olah_22 = StandardScaler()
olah_03 = olah_22.fit_transform(olah_03)
olah_02 = olah_22.transform(olah_02)
olah_20 = LogisticRegression(C=0.8, max_iter=1200)
olah_20.fit(olah_03, olah_39)
olah_28 = olah_20.predict_proba(olah_02)[:, 1]
olah_24 = (olah_28 >= 0.5).astype(int)

def olah_16(olah_05, olah_31):
    olah_33 = int(np.sum((olah_05 == 1) & (olah_31 == 1)))
    olah_32 = int(np.sum((olah_05 == 0) & (olah_31 == 0)))
    olah_12 = int(np.sum((olah_05 == 0) & (olah_31 == 1)))
    olah_11 = int(np.sum((olah_05 == 1) & (olah_31 == 0)))
    olah_25 = olah_33 / (olah_33 + olah_12) if olah_33 + olah_12 else 0.0
    olah_29 = olah_33 / (olah_33 + olah_11) if olah_33 + olah_11 else 0.0
    olah_10 = 2 * olah_25 * olah_29 / (olah_25 + olah_29) if olah_25 + olah_29 else 0.0
    return np.array([[olah_32, olah_12], [olah_11, olah_33]]), olah_25, olah_29, olah_10

def olah_07(olah_05, olah_26):
    olah_06 = np.r_[np.inf, np.sort(np.unique(olah_26))[::-1], -np.inf]
    olah_13, olah_34 = [], []
    olah_23 = max(1, int(np.sum(olah_05 == 1)))
    olah_21 = max(1, int(np.sum(olah_05 == 0)))
    for olah_09 in olah_06:
        olah_30 = olah_26 >= olah_09
        olah_13.append(np.sum(olah_30 & (olah_05 == 0)) / olah_21)
        olah_34.append(np.sum(olah_30 & (olah_05 == 1)) / olah_23)
    olah_18 = sum((olah_13[olah_17] - olah_13[olah_17 - 1]) * (olah_34[olah_17] + olah_34[olah_17 - 1]) / 2
                for olah_17 in range(1, len(olah_13)))
    return float(olah_18), np.asarray(olah_13), np.asarray(olah_34)

olah_19, olah_25, olah_27, olah_10 = olah_16(olah_38, olah_24)
olah_08, olah_14, olah_35 = olah_07(olah_38.to_numpy() if hasattr(olah_38, "to_numpy") else olah_38, olah_28)
print("=== VERIFIKASI UKURAN KINERJA KLASIFIKASI ===")
print("Akurasi:", round(accuracy_score(olah_38, olah_24), 4))
print("Confusion matrix manual:\n", olah_19)
print("Confusion matrix sklearn:\n", confusion_matrix(olah_38, olah_24))
print("Precision manual / sklearn:", round(olah_25, 4), round(precision_score(olah_38, olah_24, zero_division=0), 4))
print("Recall manual / sklearn:", round(olah_27, 4), round(recall_score(olah_38, olah_24, zero_division=0), 4))
print("F1 manual / sklearn:", round(olah_10, 4), round(f1_score(olah_38, olah_24, zero_division=0), 4))
print("AUC manual / sklearn:", round(olah_08, 4), round(roc_auc_score(olah_38, olah_28), 4))
olah_15, olah_36, olah_04 = roc_curve(olah_38, olah_28)
print("Jumlah titik ROC manual:", len(olah_14))
print("Jumlah titik ROC sklearn:", len(olah_15))
assert np.allclose(olah_19, confusion_matrix(olah_38, olah_24))
assert abs(olah_08 - roc_auc_score(olah_38, olah_28)) < 1e-6
print("Pencocokan metrik manual selesai.")
# True positive dan false positive dihitung langsung dari label prediksi.

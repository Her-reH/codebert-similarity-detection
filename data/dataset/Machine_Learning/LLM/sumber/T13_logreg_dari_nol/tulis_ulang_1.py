import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix

olah_01, olah_28 = make_classification(n_samples=720, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=1.05, flip_y=0.045,
                           random_state=61)
olah_03, olah_02, olah_30, olah_29 = train_test_split(
    olah_01, olah_28, test_size=0.25, random_state=61, stratify=olah_28
)
olah_25 = StandardScaler()
olah_03 = olah_25.fit_transform(olah_03)
olah_02 = olah_25.transform(olah_02)
olah_10 = olah_03.shape[1]
olah_11 = np.zeros(olah_10)
olah_04 = 0.0
olah_12 = 0.08
olah_05 = 1400
olah_24 = []

def olah_26(olah_31):
    olah_16 = np.clip(olah_31, -35, 35)
    return 1.0 / (1.0 + np.exp(-olah_16))

def olah_09(olah_27, olah_17):
    olah_18 = np.clip(olah_17, 1e-9, 1 - 1e-9)
    return -np.mean(olah_27 * np.log(olah_18) + (1-olah_27) * np.log(1-olah_18))

for olah_13 in range(olah_05):
    olah_19 = olah_26(olah_03 @ olah_11 + olah_04)
    olah_06 = olah_19 - olah_30
    olah_08 = (olah_03.T @ olah_06) / len(olah_30)
    olah_07 = float(np.mean(olah_06))
    olah_11 -= olah_12 * olah_08
    olah_04 -= olah_12 * olah_07
    if olah_13 % max(1, olah_05 // 8) == 0:
        olah_24.append(olah_09(olah_30, olah_26(olah_03 @ olah_11 + olah_04)))
olah_22 = olah_26(olah_02 @ olah_11 + olah_04)
olah_20 = (olah_22 >= 0.5).astype(int)
olah_14 = log_loss(olah_29, olah_22)
olah_15 = LogisticRegression(C=1.0, max_iter=1800)
olah_15.fit(olah_03, olah_30)
olah_23 = olah_15.predict_proba(olah_02)[:, 1]
olah_21 = olah_15.predict(olah_02)
print("=== UJI REGRESI LOGISTIK MANUAL ===")
print("Jumlah fitur:", olah_10, "| iterasi:", olah_05, "| learning rate:", olah_12)
print("Loss manual:", round(olah_14, 4))
print("Loss sklearn:", round(log_loss(olah_29, olah_23), 4))
print("Akurasi manual:", round(accuracy_score(olah_29, olah_20), 4))
print("Akurasi sklearn:", round(accuracy_score(olah_29, olah_21), 4))
print("Confusion matrix manual:\n", confusion_matrix(olah_29, olah_20))
print("Koefisien hasil optimasi:", np.round(olah_11, 3))
print("Bias hasil optimasi:", round(olah_04, 4))
print("Catatan loss selama pelatihan:", np.round(olah_24, 4))
print("Selisih prediksi yang tidak sama:", int(np.sum(olah_20 != olah_21)))
print("Probabilitas tiga data:", np.round(olah_22[:3], 3))
assert np.isfinite(olah_11).all() and np.isfinite(olah_22).all()
assert len(olah_24) >= 2
print("Implementasi manual berhasil diuji.")

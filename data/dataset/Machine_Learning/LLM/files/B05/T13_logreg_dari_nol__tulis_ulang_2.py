import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix


def susun_10():
    susun_01, susun_29 = make_classification(n_samples=860, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.25, flip_y=0.045,
                               random_state=97)
    susun_03, susun_02, susun_31, susun_30 = train_test_split(
        susun_01, susun_29, test_size=0.22, random_state=97, stratify=susun_29
    )
    susun_26 = StandardScaler()
    susun_03 = susun_26.fit_transform(susun_03)
    susun_02 = susun_26.transform(susun_02)
    susun_11 = susun_03.shape[1]
    susun_12 = np.zeros(susun_11)
    susun_04 = 0.0
    susun_13 = 0.06
    susun_05 = 1700
    susun_25 = []

    def susun_27(susun_32):
        susun_17 = np.clip(susun_32, -35, 35)
        return 1.0 / (1.0 + np.exp(-susun_17))

    def susun_09(susun_28, susun_18):
        susun_19 = np.clip(susun_18, 1e-9, 1 - 1e-9)
        return -np.mean(susun_28 * np.log(susun_19) + (1-susun_28) * np.log(1-susun_19))

    for susun_14 in range(susun_05):
        susun_20 = susun_27(susun_03 @ susun_12 + susun_04)
        susun_06 = susun_20 - susun_31
        susun_08 = (susun_03.T @ susun_06) / len(susun_31)
        susun_07 = float(np.mean(susun_06))
        susun_12 -= susun_13 * susun_08
        susun_04 -= susun_13 * susun_07
        if susun_14 % max(1, susun_05 // 8) == 0:
            susun_25.append(susun_09(susun_31, susun_27(susun_03 @ susun_12 + susun_04)))
    susun_23 = susun_27(susun_02 @ susun_12 + susun_04)
    susun_21 = (susun_23 >= 0.5).astype(int)
    susun_15 = log_loss(susun_30, susun_23)
    susun_16 = LogisticRegression(C=1.0, max_iter=1800)
    susun_16.fit(susun_03, susun_31)
    susun_24 = susun_16.predict_proba(susun_02)[:, 1]
    susun_22 = susun_16.predict(susun_02)
    print("=== UJI REGRESI LOGISTIK MANUAL ===")
    print("Jumlah fitur:", susun_11, "| iterasi:", susun_05, "| learning rate:", susun_13)
    print("Loss manual:", round(susun_15, 4))
    print("Loss sklearn:", round(log_loss(susun_30, susun_24), 4))
    print("Akurasi manual:", round(accuracy_score(susun_30, susun_21), 4))
    print("Akurasi sklearn:", round(accuracy_score(susun_30, susun_22), 4))
    print("Confusion matrix manual:\n", confusion_matrix(susun_30, susun_21))
    print("Koefisien hasil optimasi:", np.round(susun_12, 3))
    print("Bias hasil optimasi:", round(susun_04, 4))
    print("Catatan loss selama pelatihan:", np.round(susun_25, 4))
    print("Selisih prediksi yang tidak sama:", int(np.sum(susun_21 != susun_22)))
    print("Probabilitas tiga data:", np.round(susun_23[:3], 3))
    assert np.isfinite(susun_12).all() and np.isfinite(susun_23).all()
    assert len(susun_25) >= 2
    print("Implementasi manual berhasil diuji.")

if __name__ == "__main__":
    susun_10()

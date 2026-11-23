import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def susun_09():
    susun_01, susun_18 = make_classification(n_samples=850, n_features=8, n_informative=5,
                               n_redundant=1, class_sep=1.15, flip_y=0.04,
                               random_state=137)
    susun_03, susun_02, susun_20, susun_19 = train_test_split(
        susun_01, susun_18, test_size=0.22, random_state=137, stratify=susun_18
    )
    susun_17 = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                          random_state=137)
    susun_04 = AdaBoostClassifier(estimator=susun_17, n_estimators=110,
                             learning_rate=0.06, random_state=137)
    susun_08 = GradientBoostingClassifier(n_estimators=110, learning_rate=0.06,
                                          max_depth=2, loss="log_loss", random_state=137)
    susun_05 = {"AdaBoost": susun_04, "Gradient Boosting": susun_08}
    susun_14 = {}
    for susun_11, susun_07 in susun_05.items():
        susun_07.fit(susun_03, susun_20)
        susun_13 = susun_07.predict(susun_02)
        susun_14[susun_11] = {
            "accuracy": accuracy_score(susun_19, susun_13),
            "precision": precision_score(susun_19, susun_13, zero_division=0),
            "recall": recall_score(susun_19, susun_13, zero_division=0),
            "f1": f1_score(susun_19, susun_13, zero_division=0)
        }
    print("=== KOMPARASI METODE BOOSTING ===")
    for susun_11, susun_06 in susun_14.items():
        print("\n", susun_11)
        for susun_10, susun_12 in susun_06.items():
            print(f"{susun_10}: {susun_12:.4f}")
    susun_15 = susun_14["AdaBoost"]["f1"] - susun_14["Gradient Boosting"]["f1"]
    susun_16 = max(susun_14, key=lambda susun_11: susun_14[susun_11]["f1"])
    print("\nModel dengan F1 tertinggi:", susun_16)
    print("Selisih F1 AdaBoost - Gradient Boosting:", round(susun_15, 4))
    print("Jumlah weak learner AdaBoost:", len(susun_04.estimators_))
    print("Jumlah tahap Gradient Boosting:", susun_08.n_estimators)
    print("Distribusi target train:", np.bincount(susun_20))
    print("Distribusi target test:", np.bincount(susun_19))
    assert all(np.isfinite(list(susun_12.values())).all() for susun_12 in susun_14.values())
    print("Eksperimen boosting selesai.")

if __name__ == "__main__":
    susun_09()
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.

import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

olah_01, olah_17 = make_classification(n_samples=730, n_features=8, n_informative=5,
                           n_redundant=1, class_sep=1.0, flip_y=0.04,
                           random_state=97)
olah_03, olah_02, olah_19, olah_18 = train_test_split(
    olah_01, olah_17, test_size=0.25, random_state=97, stratify=olah_17
)
olah_16 = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                      random_state=97)
olah_04 = AdaBoostClassifier(estimator=olah_16, n_estimators=90,
                         learning_rate=0.08, random_state=97)
olah_08 = GradientBoostingClassifier(n_estimators=90, learning_rate=0.08,
                                      max_depth=2, loss="log_loss", random_state=97)
olah_05 = {"AdaBoost": olah_04, "Gradient Boosting": olah_08}
olah_13 = {}
for olah_10, olah_07 in olah_05.items():
    olah_07.fit(olah_03, olah_19)
    olah_12 = olah_07.predict(olah_02)
    olah_13[olah_10] = {
        "accuracy": accuracy_score(olah_18, olah_12),
        "precision": precision_score(olah_18, olah_12, zero_division=0),
        "recall": recall_score(olah_18, olah_12, zero_division=0),
        "f1": f1_score(olah_18, olah_12, zero_division=0)
    }
print("=== KOMPARASI METODE BOOSTING ===")
for olah_10, olah_06 in olah_13.items():
    print("\n", olah_10)
    for olah_09, olah_11 in olah_06.items():
        print(f"{olah_09}: {olah_11:.4f}")
olah_14 = olah_13["AdaBoost"]["f1"] - olah_13["Gradient Boosting"]["f1"]
olah_15 = max(olah_13, key=lambda olah_10: olah_13[olah_10]["f1"])
print("\nModel dengan F1 tertinggi:", olah_15)
print("Selisih F1 AdaBoost - Gradient Boosting:", round(olah_14, 4))
print("Jumlah weak learner AdaBoost:", len(olah_04.estimators_))
print("Jumlah tahap Gradient Boosting:", olah_08.n_estimators)
print("Distribusi target train:", np.bincount(olah_19))
print("Distribusi target test:", np.bincount(olah_18))
assert all(np.isfinite(list(olah_11.values())).all() for olah_11 in olah_13.values())
print("Eksperimen boosting selesai.")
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
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.

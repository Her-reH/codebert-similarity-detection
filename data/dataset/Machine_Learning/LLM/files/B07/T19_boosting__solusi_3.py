import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


class EksperimenKampus:
    def jalankan(self):
        X, y = make_classification(n_samples=660, n_features=8, n_informative=5,
                                   n_redundant=1, class_sep=0.95, flip_y=0.04,
                                   random_state=191)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.27, random_state=191, stratify=y
        )
        weak_learner = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                              random_state=191)
        ada = AdaBoostClassifier(estimator=weak_learner, n_estimators=80,
                                 learning_rate=0.1, random_state=191)
        gradient = GradientBoostingClassifier(n_estimators=80, learning_rate=0.1,
                                              max_depth=2, loss="log_loss", random_state=191)
        algoritma = {"AdaBoost": ada, "Gradient Boosting": gradient}
        rekap = {}
        for nama, estimator in algoritma.items():
            estimator.fit(X_train, y_train)
            prediksi = estimator.predict(X_test)
            rekap[nama] = {
                "accuracy": accuracy_score(y_test, prediksi),
                "precision": precision_score(y_test, prediksi, zero_division=0),
                "recall": recall_score(y_test, prediksi, zero_division=0),
                "f1": f1_score(y_test, prediksi, zero_division=0)
            }
        print("=== PERBANDINGAN ALGORITMA BOOSTING ===")
        for nama, angka in rekap.items():
            print("\n", nama)
            for metrik, nilai in angka.items():
                print(f"{metrik}: {nilai:.4f}")
        selisih = rekap["AdaBoost"]["f1"] - rekap["Gradient Boosting"]["f1"]
        terbaik = max(rekap, key=lambda nama: rekap[nama]["f1"])
        print("\nModel dengan F1 tertinggi:", terbaik)
        print("Selisih F1 AdaBoost - Gradient Boosting:", round(selisih, 4))
        print("Jumlah weak learner AdaBoost:", len(ada.estimators_))
        print("Jumlah tahap Gradient Boosting:", gradient.n_estimators)
        print("Distribusi target train:", np.bincount(y_train))
        print("Distribusi target test:", np.bincount(y_test))
        assert all(np.isfinite(list(nilai.values())).all() for nilai in rekap.values())
        print("Eksperimen boosting selesai.")

if __name__ == "__main__":
    EksperimenKampus().jalankan()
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

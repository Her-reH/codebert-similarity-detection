import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def susun_05():
    susun_01, susun_15 = make_moons(n_samples=640, noise=0.28, random_state=149)
    susun_03, susun_02, susun_17, susun_16 = train_test_split(
        susun_01, susun_15, test_size=0.23, random_state=149, stratify=susun_15
    )
    susun_12 = StandardScaler()
    susun_14 = susun_12.fit_transform(susun_03)
    susun_13 = susun_12.transform(susun_02)
    susun_08 = {
        "linear": SVC(kernel="linear", C=1.6),
        "rbf": SVC(kernel="rbf", C=1.6, gamma=0.6),
        "poly": SVC(kernel="poly", degree=4, C=1.6, gamma="scale", coef0=1)
    }
    susun_04 = []
    for susun_07, susun_06 in susun_08.items():
        susun_06.fit(susun_14, susun_17)
        susun_10 = susun_06.predict(susun_13)
        susun_04.append({
            "kernel": susun_07,
            "accuracy": accuracy_score(susun_16, susun_10),
            "precision": precision_score(susun_16, susun_10, zero_division=0),
            "recall": recall_score(susun_16, susun_10, zero_division=0),
            "f1": f1_score(susun_16, susun_10, zero_division=0),
            "support_vector": len(susun_06.support_)
        })
    susun_11 = pd.DataFrame(susun_04).sort_values("f1", ascending=False)
    print("=== HASIL PENGUJIAN KERNEL SVM ===")
    print("Banyak titik:", len(susun_01))
    print("Bentuk data latih/uji:", susun_14.shape, susun_13.shape)
    print(susun_11.round(4).to_string(index=False))
    susun_09 = str(susun_11.iloc[0]["kernel"])
    print("Kernel dengan F1 tertinggi:", susun_09)
    for susun_07, susun_06 in susun_08.items():
        print(f"{susun_07}: support vector per kelas = {susun_06.n_support_.tolist()}")
    print("Rata-rata fitur setelah scaling:", np.round(susun_14.mean(axis=0), 5))
    print("Simpangan baku fitur setelah scaling:", np.round(susun_14.std(axis=0), 4))
    print("Jumlah support vector paling sedikit:", int(susun_11["support_vector"].min()))
    assert set(susun_11["kernel"]) == {"linear", "rbf", "poly"}
    assert np.isfinite(susun_11.select_dtypes("number")).all().all()
    print("Pengujian kernel SVM selesai.")

if __name__ == "__main__":
    susun_05()
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.

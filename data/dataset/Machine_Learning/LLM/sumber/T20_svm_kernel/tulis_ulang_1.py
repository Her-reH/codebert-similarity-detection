import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

olah_01, olah_14 = make_moons(n_samples=520, noise=0.24, random_state=101)
olah_03, olah_02, olah_16, olah_15 = train_test_split(
    olah_01, olah_14, test_size=0.25, random_state=101, stratify=olah_14
)
olah_11 = StandardScaler()
olah_13 = olah_11.fit_transform(olah_03)
olah_12 = olah_11.transform(olah_02)
olah_07 = {
    "linear": SVC(kernel="linear", C=1.2),
    "rbf": SVC(kernel="rbf", C=1.2, gamma=0.8),
    "poly": SVC(kernel="poly", degree=3, C=1.2, gamma="scale", coef0=1)
}
olah_04 = []
for olah_06, olah_05 in olah_07.items():
    olah_05.fit(olah_13, olah_16)
    olah_09 = olah_05.predict(olah_12)
    olah_04.append({
        "kernel": olah_06,
        "accuracy": accuracy_score(olah_15, olah_09),
        "precision": precision_score(olah_15, olah_09, zero_division=0),
        "recall": recall_score(olah_15, olah_09, zero_division=0),
        "f1": f1_score(olah_15, olah_09, zero_division=0),
        "support_vector": len(olah_05.support_)
    })
olah_10 = pd.DataFrame(olah_04).sort_values("f1", ascending=False)
print("=== HASIL PENGUJIAN KERNEL SVM ===")
print("Banyak titik:", len(olah_01))
print("Bentuk data latih/uji:", olah_13.shape, olah_12.shape)
print(olah_10.round(4).to_string(index=False))
olah_08 = str(olah_10.iloc[0]["kernel"])
print("Kernel dengan F1 tertinggi:", olah_08)
for olah_06, olah_05 in olah_07.items():
    print(f"{olah_06}: support vector per kelas = {olah_05.n_support_.tolist()}")
print("Rata-rata fitur setelah scaling:", np.round(olah_13.mean(axis=0), 5))
print("Simpangan baku fitur setelah scaling:", np.round(olah_13.std(axis=0), 4))
print("Jumlah support vector paling sedikit:", int(olah_10["support_vector"].min()))
assert set(olah_10["kernel"]) == {"linear", "rbf", "poly"}
assert np.isfinite(olah_10.select_dtypes("number")).all().all()
print("Pengujian kernel SVM selesai.")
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
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.

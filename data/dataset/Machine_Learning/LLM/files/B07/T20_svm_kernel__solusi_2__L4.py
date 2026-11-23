from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score
from sklearn.metrics import f1_score
from sklearn.svm import SVC
from sklearn.metrics import recall_score
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd
import numpy as np

def jalankan_eksperimen():
    X, y = make_moons(n_samples=640, noise=0.28, random_state=149)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.23, random_state=149, stratify=y
    )
    scaler = StandardScaler()
    train_scaled = scaler.fit_transform(X_train)
    test_scaled = scaler.transform(X_test)
    opsi = {
        "linear": SVC(kernel="linear", C=1.6),
        "rbf": SVC(kernel="rbf", C=1.6, gamma=0.6),
        "poly": SVC(kernel="poly", degree=4, C=1.6, gamma="scale", coef0=1)
    }
    catatan = []
    for nama, mesin in opsi.items():
        mesin.fit(train_scaled, y_train)
        pred = mesin.predict(test_scaled)
        catatan.append({
            "kernel": nama,
            "accuracy": accuracy_score(y_test, pred),
            "precision": precision_score(y_test, pred, zero_division=0),
            "recall": recall_score(y_test, pred, zero_division=0),
            "f1": f1_score(y_test, pred, zero_division=0),
            "support_vector": len(mesin.support_)
        })
    ringkasan = pd.DataFrame(catatan).sort_values("f1", ascending=False)
    print("=== EVALUASI SVM BERBAGAI KERNEL ===")
    print("Banyak titik:", len(X))
    print("Bentuk data latih/uji:", train_scaled.shape, test_scaled.shape)
    print(ringkasan.round(4).to_string(index=False))
    pilihan = str(ringkasan.iloc[0]["kernel"])
    print("Kernel dengan F1 tertinggi:", pilihan)
    for nama, mesin in opsi.items():
        print(f"{nama}: support vector per kelas = {mesin.n_support_.tolist()}")
    print("Rata-rata fitur setelah scaling:", np.round(train_scaled.mean(axis=0), 5))
    print("Simpangan baku fitur setelah scaling:", np.round(train_scaled.std(axis=0), 4))
    print("Jumlah support vector paling sedikit:", int(ringkasan["support_vector"].min()))
    assert {"linear", "rbf", "poly"} == set(ringkasan["kernel"])
    assert np.isfinite(ringkasan.select_dtypes("number")).all().all()
    print("Pengujian kernel SVM selesai.")

if "__main__" == __name__:
    jalankan_eksperimen()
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

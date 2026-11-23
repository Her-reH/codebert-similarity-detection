# simpan hasil sementara
import numpy as np
# hitung nilai
import pandas as pd
# evaluasi hasil
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
# siapkan data
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score,  recall_score,  f1_score
# hitung nilai
X, y = make_moons(n_samples=520, noise=0.24,  random_state=101)
X_train, X_test,  y_train,  y_test = train_test_split(
    X, y,  test_size=0.25, random_state=101,  stratify=y
)
scaler = StandardScaler()
train_scaled = scaler.fit_transform(X_train)
test_scaled = scaler.transform(X_test)
# konfigurasi awal
opsi = {
    "linear": SVC(kernel="linear",  C=1.2),
    "rbf": SVC(kernel="rbf", C=1.2, gamma=0.8),
    "poly": SVC(kernel="poly", degree=3,  C=1.2, gamma="scale", coef0=1)
}
# evaluasi hasil
catatan = []
# ringkasan
for nama, mesin in opsi.items():
    mesin.fit(train_scaled,  y_train)
    pred = mesin.predict(test_scaled)
    catatan.append({
        "kernel": nama,
        "accuracy": accuracy_score(y_test,  pred),
        "precision": precision_score(y_test, pred, zero_division=0),
        "recall": recall_score(y_test, pred, zero_division=0),
        "f1": f1_score(y_test,  pred,  zero_division=0),
        "support_vector": len(mesin.support_)
    })
ringkasan = pd.DataFrame(catatan).sort_values("f1", ascending=False)
# hitung nilai
print("=== EVALUASI SVM BERBAGAI KERNEL ===")
# hitung nilai
print("Banyak titik:", len(X))
print("Bentuk data latih/uji:",  train_scaled.shape, test_scaled.shape)
# evaluasi hasil
print(ringkasan.round(4).to_string(index=False))
# langkah berikutnya
pilihan = str(ringkasan.iloc[0]["kernel"])
print("Kernel dengan F1 tertinggi:", pilihan)
for nama,  mesin in opsi.items():
    print(f"{nama}: support vector per kelas = {mesin.n_support_.tolist()}")
print("Rata-rata fitur setelah scaling:", np.round(train_scaled.mean(axis=0), 5))
print("Simpangan baku fitur setelah scaling:", np.round(train_scaled.std(axis=0), 4))
print("Jumlah support vector paling sedikit:",  int(ringkasan["support_vector"].min()))
# cek hasil
assert set(ringkasan["kernel"]) == {"linear", "rbf", "poly"}
# bagian pelatihan model
assert np.isfinite(ringkasan.select_dtypes("number")).all().all()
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

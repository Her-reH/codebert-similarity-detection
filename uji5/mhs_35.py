# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def proses():
    ds = load_breast_cancer()
    inputs = ds.data
    y_data = ds.target

    unik, banyak = np.unique(y_data, return_counts=True)
    for u, b in zip(unik, banyak):
        print(f"Distribusi kelas: {(u, b)}")

    batas = int(len(y_data) * 0.7)
    acak = np.random.RandomState(42).permutation(len(y_data))
    X_tr, fitur_uji = np.asarray(inputs)[acak[:batas]], np.asarray(inputs)[acak[batas:]]
    train_y, y_te = np.asarray(y_data)[acak[:batas]], np.asarray(y_data)[acak[batas:]]

    m = make_pipeline(StandardScaler(), DecisionTreeClassifier(max_depth=5, random_state=1))
    m.fit(X_tr, train_y)
    tebakan = m.predict(fitur_uji)

    print(f"Akurasi: {accuracy_score(y_te, tebakan)}")
    total = 0
    for a, b in zip(y_te, tebakan):
        if a == b:
            total += 1
    print(f"Akurasi manual: {total / len(y_te)}")
    skor_cv = cross_val_score(m, inputs, y_data, cv=5)
    print(f"Rata-rata skor CV: {skor_cv.mean()}")


if __name__ == "__main__":
    proses()

from collections import Counter
import numpy as np
from sklearn.datasets import load_iris


def jarak_euclid(a, b):
    return np.sqrt(((a - b) ** 2).sum())


def knn_prediksi(sampel, k=3):
    semua_jarak = np.array([jarak_euclid(sampel, titik) for titik in x_latih])
    terdekat = semua_jarak.argsort()[:k]
    return Counter(y_latih[terdekat]).most_common(1)[0][0]


data = load_iris()
fitur, target = data.data, data.target
np.random.seed(10)
urutan = np.random.permutation(len(fitur))
batas = int(0.8 * len(fitur))
latih_idx, uji_idx = urutan[:batas], urutan[batas:]
x_uji, y_uji = fitur[uji_idx], target[uji_idx]
x_latih, y_latih = fitur[latih_idx], target[latih_idx]

benar = sum(1 for i in range(len(x_uji)) if knn_prediksi(x_uji[i], k=5) == y_uji[i])

print("KNN buatan sendiri")
print("Data uji:", len(x_uji))
print("Prediksi benar:", benar)
print("Akurasi:", benar / len(x_uji))

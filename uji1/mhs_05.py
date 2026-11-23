import numpy as np
from collections import Counter
from sklearn.datasets import load_iris

np.random.seed(10)
data = load_iris()
fitur, target = data.data, data.target

urutan = np.random.permutation(len(fitur))
batas = int(0.8 * len(fitur))
latih_idx, uji_idx = urutan[:batas], urutan[batas:]
x_latih, y_latih = fitur[latih_idx], target[latih_idx]
x_uji, y_uji = fitur[uji_idx], target[uji_idx]


def jarak_euclid(a, b):
    return np.sqrt(np.sum((a - b) ** 2))


def knn_prediksi(sampel, k=3):
    semua_jarak = [jarak_euclid(sampel, titik) for titik in x_latih]
    terdekat = np.argsort(semua_jarak)[:k]
    pilihan = Counter(y_latih[terdekat]).most_common(1)
    return pilihan[0][0]


benar = 0
for i in range(len(x_uji)):
    hasil = knn_prediksi(x_uji[i], k=5)
    if hasil == y_uji[i]:
        benar = benar + 1

print("KNN buatan sendiri")
print("Data uji:", len(x_uji))
print("Prediksi benar:", benar)
print("Akurasi:", benar / len(x_uji))

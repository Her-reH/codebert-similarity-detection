import numpy as np
from sklearn.metrics import silhouette_score

np.random.seed(9)
pusat_asli = np.array([[2, 2], [8, 3], [5, 8]])
data = np.vstack([np.random.randn(60, 2) + c for c in pusat_asli])


def inisialisasi(data, k):
    indeks = np.random.choice(len(data), k, replace=False)
    return data[indeks].copy()


def tetapkan_cluster(data, pusat):
    jarak = np.linalg.norm(data[:, None, :] - pusat[None, :, :], axis=2)
    return jarak.argmin(axis=1)


def kmeans_sederhana(data, k, maks_iterasi=50):
    pusat = inisialisasi(data, k)
    for _ in range(maks_iterasi):
        label = tetapkan_cluster(data, pusat)
        for j in range(k):
            anggota = data[label == j]
            if len(anggota) > 0:
                pusat[j] = anggota.mean(axis=0)
    return label, pusat


print("Perbandingan jumlah cluster")
for k in range(2, 6):
    label, pusat = kmeans_sederhana(data, k)
    sse = sum(np.sum((data[label == j] - pusat[j]) ** 2) for j in range(k))
    print(f"k={k}: SSE={sse:.1f}, silhouette={silhouette_score(data, label):.3f}")

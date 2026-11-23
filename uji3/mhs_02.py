import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X, _ = make_blobs(n_samples=300, centers=5, cluster_std=1.1, random_state=11)

print("Metode elbow dan silhouette")
inersia, siluet = [], []
rentang_k = range(2, 10)
for k in rentang_k:
    km = KMeans(n_clusters=k, n_init=10, random_state=11).fit(X)
    inersia.append(km.inertia_)
    siluet.append(silhouette_score(X, km.labels_))
    print(f"k={k}  inertia={km.inertia_:9.2f}  silhouette={siluet[-1]:.3f}")

penurunan = np.diff(inersia)
print("Penurunan inertia antar k:", np.round(penurunan, 1))
k_pilih = list(rentang_k)[int(np.argmax(siluet))]
print("k dengan silhouette tertinggi:", k_pilih)

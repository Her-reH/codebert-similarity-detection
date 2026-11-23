import numpy as np
from sklearn.datasets import make_moons
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

bentuk, _ = make_moons(n_samples=300, noise=0.07, random_state=14)
bentuk = StandardScaler().fit_transform(bentuk)

print("Pencarian nilai eps untuk DBSCAN")
for eps in [0.1, 0.2, 0.3, 0.4, 0.6]:
    db = DBSCAN(eps=eps, min_samples=5).fit(bentuk)
    label = db.labels_
    n_cluster = len(set(label)) - (1 if -1 in label else 0)
    n_noise = int(np.sum(label == -1))
    print(f"eps={eps:.1f}: {n_cluster} cluster, {n_noise} noise")

akhir = DBSCAN(eps=0.3, min_samples=5).fit_predict(bentuk)
unik, jumlah = np.unique(akhir, return_counts=True)
print("Distribusi label akhir:", dict(zip(unik.tolist(), jumlah.tolist())))

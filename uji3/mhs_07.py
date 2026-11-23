import numpy as np
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

anggur = load_wine()
skaler = StandardScaler()
fitur = skaler.fit_transform(anggur.data)

pca = PCA(n_components=2, random_state=0)
dua_dimensi = pca.fit_transform(fitur)
print("Variansi dijelaskan PCA:", np.round(pca.explained_variance_ratio_, 3))

km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(fitur)
pusat_asli = skaler.inverse_transform(km.cluster_centers_)

print("Pusat cluster pada skala asli (4 fitur pertama):")
for i, pusat in enumerate(pusat_asli):
    print(i, dict(zip(anggur.feature_names[:4], np.round(pusat[:4], 2))))

for c in range(3):
    titik = dua_dimensi[km.labels_ == c]
    print(f"Cluster {c}: pusat di bidang PCA {np.round(titik.mean(axis=0), 2)}")

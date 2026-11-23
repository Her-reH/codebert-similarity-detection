from sklearn.datasets import make_blobs
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score
from sklearn.preprocessing import StandardScaler

titik, _ = make_blobs(n_samples=250, centers=4, cluster_std=[0.8, 1.2, 1.0, 1.5], random_state=8)
titik = StandardScaler().fit_transform(titik)

metode = {
    "KMeans": KMeans(n_clusters=4, n_init=10, random_state=8),
    "Agglomerative ward": AgglomerativeClustering(n_clusters=4, linkage="ward"),
    "Agglomerative average": AgglomerativeClustering(n_clusters=4, linkage="average"),
}

print(f"{'Metode':24s} {'Silhouette':>10s} {'DBI':>8s}")
for nama, algo in metode.items():
    label = algo.fit_predict(titik)
    print(f"{nama:24s} {silhouette_score(titik, label):10.3f} {davies_bouldin_score(titik, label):8.3f}")
print("Semakin tinggi silhouette dan semakin rendah DBI, semakin baik.")

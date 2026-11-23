# Segmentasi pelanggan dengan K-Means
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

np.random.seed(3)
pelanggan = pd.DataFrame({
    "umur": np.random.randint(18, 65, 200),
    "pendapatan": np.random.normal(8, 3, 200).clip(2, None).round(1),
    "skor_belanja": np.random.randint(1, 100, 200),
})
print(pelanggan.head())

skala = StandardScaler()
data_skala = skala.fit_transform(pelanggan)

kmeans = KMeans(n_clusters=4, n_init=10, random_state=3)
pelanggan["cluster"] = kmeans.fit_predict(data_skala)

print("Jumlah anggota tiap cluster:")
print(pelanggan["cluster"].value_counts().sort_index())
print("Rata-rata fitur tiap cluster:")
print(pelanggan.groupby("cluster").mean().round(2))
print("Inertia:", round(kmeans.inertia_, 2))

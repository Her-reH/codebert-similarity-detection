import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import KMeans


def ringkas_segmen(df, kelompok):
    hasil = df.assign(segmen=kelompok).groupby("segmen").agg(
        jumlah=("kunjungan", "size"),
        rata_kunjungan=("kunjungan", "mean"),
        rata_nominal=("nominal", "mean"),
        rata_jeda=("jeda_hari", "mean"),
    )
    return hasil.round(1)


def jalankan_kmeans(df, banyak_cluster):
    terskala = MinMaxScaler().fit_transform(df)
    km = KMeans(n_clusters=banyak_cluster, n_init=15, random_state=42)
    return km.fit_predict(terskala), km


def data_pelanggan(banyak=180):
    gen = np.random.default_rng(42)
    return pd.DataFrame({
        "kunjungan": gen.poisson(6, banyak),
        "nominal": gen.gamma(2.0, 400, banyak).round(0),
        "jeda_hari": gen.integers(1, 120, banyak),
    })


df = data_pelanggan()
kelompok, km = jalankan_kmeans(df, 3)
tabel_segmen = ringkas_segmen(df, kelompok)
print(tabel_segmen)
print("Segmen pelanggan paling bernilai:", tabel_segmen["rata_nominal"].idxmax())

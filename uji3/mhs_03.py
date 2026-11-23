import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler


def bangkitkan_transaksi(n=180):
    acak = np.random.default_rng(42)
    return pd.DataFrame({
        "frekuensi": acak.poisson(6, n),
        "total_belanja": acak.gamma(2.0, 400, n).round(0),
        "hari_terakhir": acak.integers(1, 120, n),
    })


def kelompokkan(tabel, k):
    normal = MinMaxScaler().fit_transform(tabel)
    model = KMeans(n_clusters=k, n_init=15, random_state=42)
    return model.fit_predict(normal), model


def profil(tabel, label):
    hasil = tabel.assign(segmen=label).groupby("segmen").agg(
        jumlah=("frekuensi", "size"),
        rata_frekuensi=("frekuensi", "mean"),
        rata_belanja=("total_belanja", "mean"),
        rata_hari=("hari_terakhir", "mean"),
    )
    return hasil.round(1)


transaksi = bangkitkan_transaksi()
label, model = kelompokkan(transaksi, 3)
print(profil(transaksi, label))
print("Segmen pelanggan paling bernilai:", profil(transaksi, label)["rata_belanja"].idxmax())

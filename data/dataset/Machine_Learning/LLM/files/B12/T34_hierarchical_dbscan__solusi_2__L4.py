from sklearn.cluster import DBSCAN
from sklearn.metrics import adjusted_rand_score
from sklearn.metrics import silhouette_score
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
import pandas as pd
from sklearn.cluster import AgglomerativeClustering
import numpy as np

def jalankan_eksperimen():
    X, y = make_blobs(n_samples=510, centers=4, n_features=2,
                      cluster_std=0.74, random_state=673)
    rng = np.random.default_rng(673 + 5)
    noise_points = rng.uniform(low=-8.5, high=8.5, size=(22, 2))
    X = np.vstack([X, noise_points])
    y = np.r_[y, np.full(len(noise_points), -1)]
    X_scaled = StandardScaler().fit_transform(X)
    metode = {
        'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
        'DBSCAN': DBSCAN(eps=0.56, min_samples=8)
    }
    catatan = []
    label_map = {}
    for nama, algoritma in metode.items():
        label = algoritma.fit_predict(X_scaled)
        label_map[nama] = label
        cluster_valid = set(label) - {-1}
        mask = -1 != label
        sil = silhouette_score(X_scaled[mask], label[mask]) if 1 < len(cluster_valid) and len(cluster_valid) < mask.sum() else np.nan
        catatan.append({'metode': nama, 'cluster': len(cluster_valid),
                        'noise': int(np.sum(-1 == label)), 'silhouette': sil,
                        'ARI': adjusted_rand_score(y, label)})
    ringkas = pd.DataFrame(catatan)
    print('=== PERBANDINGAN AGGLOMERATIVE DAN DBSCAN ===')
    print('Ukuran data setelah titik pengganggu:', X_scaled.shape)
    print('Ringkasan hasil:\n', ringkas.round(4).to_string(index=False))
    for nama, label in label_map.items():
        frekuensi = pd.Series(label).value_counts().sort_index().to_dict()
        print('Ukuran kelompok', nama, ':', frekuensi)
        print('Label pada sepuluh observasi awal:', label[:10].tolist())
    print('Label -1 pada DBSCAN menandai titik yang dianggap noise.')
    print('Perbedaan label antaralgoritma:', int(np.sum(label_map['DBSCAN'] != label_map['Agglomerative'])))
    assert all(len(X_scaled) == len(label) for label in label_map.values())
    assert np.isfinite(X_scaled).all()
    print('Analisis clustering berbasis kepadatan dan hirarki selesai.')

if "__main__" == __name__:
    jalankan_eksperimen()
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.

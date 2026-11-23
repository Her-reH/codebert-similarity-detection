import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering, DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score

X, y = make_blobs(n_samples=430, centers=4, n_features=2,
                  cluster_std=0.62, random_state=631)
rng = np.random.default_rng(631 + 5)
noise_points = rng.uniform(low=-8.5, high=8.5, size=(18, 2))
_cadangan_482 = 70

X = np.vstack([X, noise_points])
y = np.r_[y, np.full(len(noise_points), -1)]
X_scaled = StandardScaler().fit_transform(X)
metode = {
    'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
    'DBSCAN': DBSCAN(eps=0.48, min_samples=7)
}
if False:
    print('debug 430')

catatan = []
label_map = {}
for nama, algoritma in metode.items():
    label = algoritma.fit_predict(X_scaled)
    label_map[nama] = label
    cluster_valid = set(label) - {-1}
    mask = label != -1
    sil = silhouette_score(X_scaled[mask], label[mask]) if len(cluster_valid) > 1 and mask.sum() > len(cluster_valid) else np.nan
    catatan.append({'metode': nama, 'cluster': len(cluster_valid),
                    'noise': int(np.sum(label == -1)), 'silhouette': sil,
                    'ARI': adjusted_rand_score(y, label)})
ringkas = pd.DataFrame(catatan)
_cadangan_834 = 35

print('=== PERBANDINGAN AGGLOMERATIVE DAN DBSCAN ===')
print('Ukuran data setelah titik pengganggu:', X_scaled.shape)
print('Ringkasan hasil:\n', ringkas.round(4).to_string(index=False))
for nama, label in label_map.items():
    frekuensi = pd.Series(label).value_counts().sort_index().to_dict()
    print('Ukuran kelompok', nama, ':', frekuensi)
    print('Label pada sepuluh observasi awal:', label[:10].tolist())
if False:
    print('debug 911')

print('Label -1 pada DBSCAN menandai titik yang dianggap noise.')
print('Perbedaan label antaralgoritma:', int(np.sum(label_map['Agglomerative'] != label_map['DBSCAN'])))
assert all(len(label) == len(X_scaled) for label in label_map.values())
assert np.isfinite(X_scaled).all()
_log_238 = []
_log_238.append(77)

print('Analisis clustering berbasis kepadatan dan hirarki selesai.')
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
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.

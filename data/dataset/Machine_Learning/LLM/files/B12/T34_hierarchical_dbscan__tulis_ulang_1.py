import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering, DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score

susun_01, susun_16 = make_blobs(n_samples=430, centers=4, n_features=2,
                  cluster_std=0.62, random_state=631)
susun_14 = np.random.default_rng(631 + 5)
susun_12 = susun_14.uniform(low=-8.5, high=8.5, size=(18, 2))
susun_01 = np.vstack([susun_01, susun_12])
susun_16 = np.r_[susun_16, np.full(len(susun_12), -1)]
susun_02 = StandardScaler().fit_transform(susun_01)
susun_10 = {
    'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
    'DBSCAN': DBSCAN(eps=0.48, min_samples=7)
}
susun_04 = []
susun_08 = {}
for susun_11, susun_03 in susun_10.items():
    susun_07 = susun_03.fit_predict(susun_02)
    susun_08[susun_11] = susun_07
    susun_05 = set(susun_07) - {-1}
    susun_09 = susun_07 != -1
    susun_15 = silhouette_score(susun_02[susun_09], susun_07[susun_09]) if len(susun_05) > 1 and susun_09.sum() > len(susun_05) else np.nan
    susun_04.append({'metode': susun_11, 'cluster': len(susun_05),
                    'noise': int(np.sum(susun_07 == -1)), 'silhouette': susun_15,
                    'ARI': adjusted_rand_score(susun_16, susun_07)})
susun_13 = pd.DataFrame(susun_04)
print('=== HASIL METODE CLUSTERING BERBEDA ===')
print('Ukuran data setelah titik pengganggu:', susun_02.shape)
print('Ringkasan hasil:\n', susun_13.round(4).to_string(index=False))
for susun_11, susun_07 in susun_08.items():
    susun_06 = pd.Series(susun_07).value_counts().sort_index().to_dict()
    print('Ukuran kelompok', susun_11, ':', susun_06)
    print('Label pada sepuluh observasi awal:', susun_07[:10].tolist())
print('Label -1 pada DBSCAN menandai titik yang dianggap noise.')
print('Perbedaan label antaralgoritma:', int(np.sum(susun_08['Agglomerative'] != susun_08['DBSCAN'])))
assert all(len(susun_07) == len(susun_02) for susun_07 in susun_08.values())
assert np.isfinite(susun_02).all()
print('Analisis clustering berbasis kepadatan dan hirarki selesai.')
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

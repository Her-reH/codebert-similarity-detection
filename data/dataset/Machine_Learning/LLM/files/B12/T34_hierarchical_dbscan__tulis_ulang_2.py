import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering, DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score


def susun_07():
    susun_01, susun_17 = make_blobs(n_samples=510, centers=4, n_features=2,
                      cluster_std=0.74, random_state=673)
    susun_15 = np.random.default_rng(673 + 5)
    susun_13 = susun_15.uniform(low=-8.5, high=8.5, size=(22, 2))
    susun_01 = np.vstack([susun_01, susun_13])
    susun_17 = np.r_[susun_17, np.full(len(susun_13), -1)]
    susun_02 = StandardScaler().fit_transform(susun_01)
    susun_11 = {
        'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
        'DBSCAN': DBSCAN(eps=0.56, min_samples=8)
    }
    susun_04 = []
    susun_09 = {}
    for susun_12, susun_03 in susun_11.items():
        susun_08 = susun_03.fit_predict(susun_02)
        susun_09[susun_12] = susun_08
        susun_05 = set(susun_08) - {-1}
        susun_10 = susun_08 != -1
        susun_16 = silhouette_score(susun_02[susun_10], susun_08[susun_10]) if len(susun_05) > 1 and susun_10.sum() > len(susun_05) else np.nan
        susun_04.append({'metode': susun_12, 'cluster': len(susun_05),
                        'noise': int(np.sum(susun_08 == -1)), 'silhouette': susun_16,
                        'ARI': adjusted_rand_score(susun_17, susun_08)})
    susun_14 = pd.DataFrame(susun_04)
    print('=== HASIL METODE CLUSTERING BERBEDA ===')
    print('Ukuran data setelah titik pengganggu:', susun_02.shape)
    print('Ringkasan hasil:\n', susun_14.round(4).to_string(index=False))
    for susun_12, susun_08 in susun_09.items():
        susun_06 = pd.Series(susun_08).value_counts().sort_index().to_dict()
        print('Ukuran kelompok', susun_12, ':', susun_06)
        print('Label pada sepuluh observasi awal:', susun_08[:10].tolist())
    print('Label -1 pada DBSCAN menandai titik yang dianggap noise.')
    print('Perbedaan label antaralgoritma:', int(np.sum(susun_09['Agglomerative'] != susun_09['DBSCAN'])))
    assert all(len(susun_08) == len(susun_02) for susun_08 in susun_09.values())
    assert np.isfinite(susun_02).all()
    print('Analisis clustering berbasis kepadatan dan hirarki selesai.')

if __name__ == "__main__":
    susun_07()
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

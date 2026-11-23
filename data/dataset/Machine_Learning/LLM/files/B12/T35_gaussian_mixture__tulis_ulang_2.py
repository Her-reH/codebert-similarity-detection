import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score


def susun_05():
    susun_01, susun_13 = make_blobs(n_samples=560, centers=3, n_features=3,
                           cluster_std=0.92, random_state=677)
    susun_01[:, 1] = susun_01[:, 1] * 0.72 + 0.35 * susun_01[:, 0]
    susun_02 = StandardScaler().fit_transform(susun_01)
    susun_11 = []
    susun_10 = {}
    for susun_07 in [2, 3, 4, 5, 6]:
        susun_03 = GaussianMixture(n_components=susun_07, covariance_type='full',
                                   n_init=3, reg_covar=1e-5, random_state=677)
        susun_03.fit(susun_02)
        susun_10[susun_07] = susun_03
        susun_11.append({'komponen': susun_07, 'AIC': susun_03.aic(susun_02),
                      'BIC': susun_03.bic(susun_02), 'log_likelihood': susun_03.score(susun_02)})
    susun_12 = pd.DataFrame(susun_11)
    susun_14 = int(susun_12.loc[susun_12['BIC'].idxmin(), 'komponen'])
    susun_04 = susun_10[susun_14]
    susun_08 = susun_04.predict(susun_02)
    susun_06 = KMeans(n_clusters=susun_14, n_init=15, random_state=677)
    susun_09 = susun_06.fit_predict(susun_02)
    print('=== ESTIMASI CAMPURAN DISTRIBUSI ===')
    print('Jumlah observasi:', len(susun_02), '| dimensi:', susun_02.shape[1])
    print('AIC/BIC untuk beberapa jumlah komponen:\n', susun_12.round(2).to_string(index=False))
    print('Jumlah komponen terpilih memakai BIC:', susun_14)
    print('Silhouette GMM:', round(silhouette_score(susun_02, susun_08), 4))
    print('Silhouette KMeans:', round(silhouette_score(susun_02, susun_09), 4))
    print('ARI GMM terhadap label asal:', round(adjusted_rand_score(susun_13, susun_08), 4))
    print('ARI KMeans terhadap label asal:', round(adjusted_rand_score(susun_13, susun_09), 4))
    print('Ukuran cluster GMM:', np.bincount(susun_08).tolist())
    print('Ukuran cluster KMeans:', np.bincount(susun_09).tolist())
    print('Probabilitas keanggotaan lima data:\n', np.round(susun_04.predict_proba(susun_02[:5]), 3))
    assert np.isfinite(susun_12[['AIC', 'BIC']].to_numpy()).all()
    assert len(susun_08) == len(susun_13)
    print('Pemilihan model campuran Gaussian selesai.')

if __name__ == "__main__":
    susun_05()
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

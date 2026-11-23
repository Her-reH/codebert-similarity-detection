import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score

susun_01, susun_12 = make_blobs(n_samples=480, centers=3, n_features=3,
                       cluster_std=0.78, random_state=641)
susun_01[:, 1] = susun_01[:, 1] * 0.55 + 0.35 * susun_01[:, 0]
susun_02 = StandardScaler().fit_transform(susun_01)
susun_10 = []
susun_09 = {}
for susun_06 in [2, 3, 4, 5, 6]:
    susun_03 = GaussianMixture(n_components=susun_06, covariance_type='full',
                               n_init=3, reg_covar=1e-5, random_state=641)
    susun_03.fit(susun_02)
    susun_09[susun_06] = susun_03
    susun_10.append({'komponen': susun_06, 'AIC': susun_03.aic(susun_02),
                  'BIC': susun_03.bic(susun_02), 'log_likelihood': susun_03.score(susun_02)})
susun_11 = pd.DataFrame(susun_10)
susun_13 = int(susun_11.loc[susun_11['BIC'].idxmin(), 'komponen'])
susun_04 = susun_09[susun_13]
susun_07 = susun_04.predict(susun_02)
susun_05 = KMeans(n_clusters=susun_13, n_init=15, random_state=641)
susun_08 = susun_05.fit_predict(susun_02)
print('=== ESTIMASI CAMPURAN DISTRIBUSI ===')
print('Jumlah observasi:', len(susun_02), '| dimensi:', susun_02.shape[1])
print('AIC/BIC untuk beberapa jumlah komponen:\n', susun_11.round(2).to_string(index=False))
print('Jumlah komponen terpilih memakai BIC:', susun_13)
print('Silhouette GMM:', round(silhouette_score(susun_02, susun_07), 4))
print('Silhouette KMeans:', round(silhouette_score(susun_02, susun_08), 4))
print('ARI GMM terhadap label asal:', round(adjusted_rand_score(susun_12, susun_07), 4))
print('ARI KMeans terhadap label asal:', round(adjusted_rand_score(susun_12, susun_08), 4))
print('Ukuran cluster GMM:', np.bincount(susun_07).tolist())
print('Ukuran cluster KMeans:', np.bincount(susun_08).tolist())
print('Probabilitas keanggotaan lima data:\n', np.round(susun_04.predict_proba(susun_02[:5]), 3))
assert np.isfinite(susun_11[['AIC', 'BIC']].to_numpy()).all()
assert len(susun_07) == len(susun_12)
print('Pemilihan model campuran Gaussian selesai.')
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
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score

susun_02, susun_16 = make_blobs(n_samples=440, centers=4, n_features=3,
                       cluster_std=0.72, random_state=619)

class susun_01:
    def __init__(susun_15, k, susun_14, max_iter=100):
        susun_15.k = k
        susun_15.rng = np.random.default_rng(susun_14)
        susun_15.max_iter = max_iter

    def fit(susun_15, susun_09):
        susun_04 = susun_15.rng.choice(len(susun_09), susun_15.k, replace=False)
        susun_15.centers_ = susun_09[susun_04].copy()
        susun_15.labels_ = np.zeros(len(susun_09), dtype=int)
        for susun_12 in range(susun_15.max_iter):
            susun_05 = np.linalg.norm(susun_09[:, None, :] - susun_15.centers_[None, :, :], axis=2)
            susun_06 = np.argmin(susun_05, axis=1)
            susun_11 = susun_15.centers_.copy()
            for susun_10 in range(susun_15.k):
                susun_03 = susun_09[susun_06 == susun_10]
                if len(susun_03):
                    susun_11[susun_10] = susun_03.mean(axis=0)
                else:
                    susun_11[susun_10] = susun_09[susun_15.rng.integers(0, len(susun_09))]
            if np.array_equal(susun_06, susun_15.labels_) and np.allclose(susun_11, susun_15.centers_):
                susun_15.labels_ = susun_06
                susun_15.centers_ = susun_11
                break
            susun_15.labels_ = susun_06
            susun_15.centers_ = susun_11
        susun_15.inertia_ = float(np.sum((susun_09 - susun_15.centers_[susun_15.labels_]) ** 2))
        susun_15.n_iter_ = susun_12 + 1
        return susun_15

susun_08 = susun_01(4, 619 + 13, 120).fit(susun_02)
susun_13 = KMeans(n_clusters=4, n_init=15, random_state=619)
susun_07 = susun_13.fit_predict(susun_02)
print('=== VALIDASI ALGORITMA PARTISI MANUAL ===')
print('Dimensi data:', susun_02.shape)
print('Iterasi manual:', susun_08.n_iter_)
print('Inertia manual:', round(susun_08.inertia_, 4))
print('Inertia sklearn:', round(float(susun_13.inertia_), 4))
print('Silhouette manual:', round(silhouette_score(susun_02, susun_08.labels_), 4))
print('Silhouette sklearn:', round(silhouette_score(susun_02, susun_07), 4))
print('ARI manual terhadap label pembentuk:', round(adjusted_rand_score(susun_16, susun_08.labels_), 4))
print('ARI sklearn terhadap label pembentuk:', round(adjusted_rand_score(susun_16, susun_07), 4))
print('Pusat cluster manual:\n', np.round(susun_08.centers_, 3))
print('Pusat cluster sklearn:\n', np.round(susun_13.cluster_centers_, 3))
assert susun_08.labels_.shape == susun_16.shape
assert np.isfinite(susun_08.centers_).all()
print('Perbandingan implementasi clustering selesai.')
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

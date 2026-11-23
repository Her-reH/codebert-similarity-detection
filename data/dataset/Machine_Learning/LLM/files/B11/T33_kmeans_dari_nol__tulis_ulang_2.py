import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score


def susun_05():
    susun_02, susun_17 = make_blobs(n_samples=530, centers=4, n_features=3,
                           cluster_std=0.88, random_state=659)

    class susun_01:
        def __init__(susun_16, k, susun_15, max_iter=100):
            susun_16.k = k
            susun_16.rng = np.random.default_rng(susun_15)
            susun_16.max_iter = max_iter

        def fit(susun_16, susun_10):
            susun_04 = susun_16.rng.choice(len(susun_10), susun_16.k, replace=False)
            susun_16.centers_ = susun_10[susun_04].copy()
            susun_16.labels_ = np.zeros(len(susun_10), dtype=int)
            for susun_13 in range(susun_16.max_iter):
                susun_06 = np.linalg.norm(susun_10[:, None, :] - susun_16.centers_[None, :, :], axis=2)
                susun_07 = np.argmin(susun_06, axis=1)
                susun_12 = susun_16.centers_.copy()
                for susun_11 in range(susun_16.k):
                    susun_03 = susun_10[susun_07 == susun_11]
                    if len(susun_03):
                        susun_12[susun_11] = susun_03.mean(axis=0)
                    else:
                        susun_12[susun_11] = susun_10[susun_16.rng.integers(0, len(susun_10))]
                if np.array_equal(susun_07, susun_16.labels_) and np.allclose(susun_12, susun_16.centers_):
                    susun_16.labels_ = susun_07
                    susun_16.centers_ = susun_12
                    break
                susun_16.labels_ = susun_07
                susun_16.centers_ = susun_12
            susun_16.inertia_ = float(np.sum((susun_10 - susun_16.centers_[susun_16.labels_]) ** 2))
            susun_16.n_iter_ = susun_13 + 1
            return susun_16

    susun_09 = susun_01(4, 659 + 13, 120).fit(susun_02)
    susun_14 = KMeans(n_clusters=4, n_init=15, random_state=659)
    susun_08 = susun_14.fit_predict(susun_02)
    print('=== VALIDASI ALGORITMA PARTISI MANUAL ===')
    print('Dimensi data:', susun_02.shape)
    print('Iterasi manual:', susun_09.n_iter_)
    print('Inertia manual:', round(susun_09.inertia_, 4))
    print('Inertia sklearn:', round(float(susun_14.inertia_), 4))
    print('Silhouette manual:', round(silhouette_score(susun_02, susun_09.labels_), 4))
    print('Silhouette sklearn:', round(silhouette_score(susun_02, susun_08), 4))
    print('ARI manual terhadap label pembentuk:', round(adjusted_rand_score(susun_17, susun_09.labels_), 4))
    print('ARI sklearn terhadap label pembentuk:', round(adjusted_rand_score(susun_17, susun_08), 4))
    print('Pusat cluster manual:\n', np.round(susun_09.centers_, 3))
    print('Pusat cluster sklearn:\n', np.round(susun_14.cluster_centers_, 3))
    assert susun_09.labels_.shape == susun_17.shape
    assert np.isfinite(susun_09.centers_).all()
    print('Perbandingan implementasi clustering selesai.')

if __name__ == "__main__":
    susun_05()
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

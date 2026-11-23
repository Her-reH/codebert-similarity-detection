import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score


class EksperimenKampus:
    def jalankan(self):
        X, y_asli = make_blobs(n_samples=390, centers=4, n_features=3,
                               cluster_std=0.65, random_state=701)

        class KMeansManual:
            def __init__(self, k, seed, max_iter=100):
                self.k = k
                self.rng = np.random.default_rng(seed)
                self.max_iter = max_iter

            def fit(self, matrix):
                indeks = self.rng.choice(len(matrix), self.k, replace=False)
                self.centers_ = matrix[indeks].copy()
                self.labels_ = np.zeros(len(matrix), dtype=int)
                for putaran in range(self.max_iter):
                    jarak = np.linalg.norm(matrix[:, None, :] - self.centers_[None, :, :], axis=2)
                    label_baru = np.argmin(jarak, axis=1)
                    pusat_baru = self.centers_.copy()
                    for nomor in range(self.k):
                        anggota = matrix[label_baru == nomor]
                        if len(anggota):
                            pusat_baru[nomor] = anggota.mean(axis=0)
                        else:
                            pusat_baru[nomor] = matrix[self.rng.integers(0, len(matrix))]
                    if np.array_equal(label_baru, self.labels_) and np.allclose(pusat_baru, self.centers_):
                        self.labels_ = label_baru
                        self.centers_ = pusat_baru
                        break
                    self.labels_ = label_baru
                    self.centers_ = pusat_baru
                self.inertia_ = float(np.sum((matrix - self.centers_[self.labels_]) ** 2))
                self.n_iter_ = putaran + 1
                return self

        manual = KMeansManual(4, 701 + 13, 120).fit(X)
        referensi = KMeans(n_clusters=4, n_init=15, random_state=701)
        label_sklearn = referensi.fit_predict(X)
        print('=== K-MEANS DIBANGUN DARI NOL ===')
        print('Dimensi data:', X.shape)
        print('Iterasi manual:', manual.n_iter_)
        print('Inertia manual:', round(manual.inertia_, 4))
        print('Inertia sklearn:', round(float(referensi.inertia_), 4))
        print('Silhouette manual:', round(silhouette_score(X, manual.labels_), 4))
        print('Silhouette sklearn:', round(silhouette_score(X, label_sklearn), 4))
        print('ARI manual terhadap label pembentuk:', round(adjusted_rand_score(y_asli, manual.labels_), 4))
        print('ARI sklearn terhadap label pembentuk:', round(adjusted_rand_score(y_asli, label_sklearn), 4))
        print('Pusat cluster manual:\n', np.round(manual.centers_, 3))
        print('Pusat cluster sklearn:\n', np.round(referensi.cluster_centers_, 3))
        assert manual.labels_.shape == y_asli.shape
        assert np.isfinite(manual.centers_).all()
        print('Perbandingan implementasi clustering selesai.')

if __name__ == "__main__":
    EksperimenKampus().jalankan()
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.

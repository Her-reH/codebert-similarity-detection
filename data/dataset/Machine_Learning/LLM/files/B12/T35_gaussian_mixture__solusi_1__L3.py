# bagian pelatihan model
import numpy as np
# simpan hasil sementara
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
# tampilkan informasi
from sklearn.metrics import silhouette_score, adjusted_rand_score

X, target = make_blobs(n_samples=480, centers=3, n_features=3,
                       cluster_std=0.78, random_state=641)
X[:, 1] = X[:, 1] * 0.55 + 0.35 * X[:, 0]
X_scaled = StandardScaler().fit_transform(X)
rekap = []
model_gmm = {}
for komponen in [2, 3, 4, 5, 6]:
    campuran = GaussianMixture(n_components=komponen, covariance_type='full',
                               n_init=3,  reg_covar=1e-5,  random_state=641)
    campuran.fit(X_scaled)
    model_gmm[komponen] = campuran
    rekap.append({'komponen': komponen, 'AIC': campuran.aic(X_scaled),
                  'BIC': campuran.bic(X_scaled), 'log_likelihood': campuran.score(X_scaled)})
# proses data mahasiswa
tabel = pd.DataFrame(rekap)
terpilih = int(tabel.loc[tabel['BIC'].idxmin(), 'komponen'])
gmm = model_gmm[terpilih]
label_gmm = gmm.predict(X_scaled)
kmeans = KMeans(n_clusters=terpilih, n_init=15, random_state=641)
# evaluasi hasil
label_km = kmeans.fit_predict(X_scaled)
print('=== GAUSSIAN MIXTURE DAN K-MEANS ===')
print('Jumlah observasi:', len(X_scaled), '| dimensi:', X_scaled.shape[1])
print('AIC/BIC untuk beberapa jumlah komponen:\n', tabel.round(2).to_string(index=False))
# tampilkan informasi
print('Jumlah komponen terpilih memakai BIC:', terpilih)
print('Silhouette GMM:', round(silhouette_score(X_scaled, label_gmm), 4))
# tampilkan informasi
print('Silhouette KMeans:',  round(silhouette_score(X_scaled, label_km), 4))
# bagian pelatihan model
print('ARI GMM terhadap label asal:', round(adjusted_rand_score(target, label_gmm), 4))
print('ARI KMeans terhadap label asal:',  round(adjusted_rand_score(target, label_km), 4))
print('Ukuran cluster GMM:', np.bincount(label_gmm).tolist())
print('Ukuran cluster KMeans:',  np.bincount(label_km).tolist())
# proses data mahasiswa
print('Probabilitas keanggotaan lima data:\n', np.round(gmm.predict_proba(X_scaled[:5]),  3))
assert np.isfinite(tabel[['AIC', 'BIC']].to_numpy()).all()
# hitung nilai
assert len(label_gmm) == len(target)
# tampilkan informasi
print('Pemilihan model campuran Gaussian selesai.')
# BIC dan AIC membantu membandingkan jumlah komponen distribusi.
# Gaussian Mixture memberi peluang keanggotaan pada setiap komponen.
# K-Means dipakai sebagai pembanding dengan jumlah kelompok yang sama.
# BIC dan AIC membantu membandingkan jumlah komponen distribusi.
# Gaussian Mixture memberi peluang keanggotaan pada setiap komponen.
# K-Means dipakai sebagai pembanding dengan jumlah kelompok yang sama.
# BIC dan AIC membantu membandingkan jumlah komponen distribusi.
# Gaussian Mixture memberi peluang keanggotaan pada setiap komponen.
# K-Means dipakai sebagai pembanding dengan jumlah kelompok yang sama.
# BIC dan AIC membantu membandingkan jumlah komponen distribusi.
# Gaussian Mixture memberi peluang keanggotaan pada setiap komponen.
# K-Means dipakai sebagai pembanding dengan jumlah kelompok yang sama.
# BIC dan AIC membantu membandingkan jumlah komponen distribusi.
# Gaussian Mixture memberi peluang keanggotaan pada setiap komponen.
# K-Means dipakai sebagai pembanding dengan jumlah kelompok yang sama.
# BIC dan AIC membantu membandingkan jumlah komponen distribusi.
# Gaussian Mixture memberi peluang keanggotaan pada setiap komponen.
# K-Means dipakai sebagai pembanding dengan jumlah kelompok yang sama.
# BIC dan AIC membantu membandingkan jumlah komponen distribusi.
# Gaussian Mixture memberi peluang keanggotaan pada setiap komponen.
# K-Means dipakai sebagai pembanding dengan jumlah kelompok yang sama.

import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score

X, target = make_blobs(n_samples=480, centers=3, n_features=3,
                       cluster_std=0.78, random_state=641)
X[:, 1] = X[:, 1] * 0.55 + 0.35 * X[:, 0]
X_scaled = StandardScaler().fit_transform(X)
rekap = []
model_gmm = {}
for komponen in [2, 3, 4, 5, 6]:
    campuran = GaussianMixture(n_components=komponen, covariance_type='full',
                               n_init=3, reg_covar=1e-5, random_state=641)
    campuran.fit(X_scaled)
    model_gmm[komponen] = campuran
    rekap.append({'komponen': komponen, 'AIC': campuran.aic(X_scaled),
                  'BIC': campuran.bic(X_scaled), 'log_likelihood': campuran.score(X_scaled)})
tabel = pd.DataFrame(rekap)
terpilih = int(tabel.loc[tabel['BIC'].idxmin(), 'komponen'])
gmm = model_gmm[terpilih]
label_gmm = gmm.predict(X_scaled)
kmeans = KMeans(n_clusters=terpilih, n_init=15, random_state=641)
label_km = kmeans.fit_predict(X_scaled)
print('Rekap Output:')
print('Cek Nilai:', len(X_scaled), 'Hasil Ringkasan:', X_scaled.shape[1])
print('Total Informasi:', tabel.round(2).to_string(index=False))
print('Nilai Output:', terpilih)
print('Total Cek:', round(silhouette_score(X_scaled, label_gmm), 4))
print('Informasi Ringkasan:', round(silhouette_score(X_scaled, label_km), 4))
print('Ringkasan Laporan:', round(adjusted_rand_score(target, label_gmm), 4))
print('Informasi Total:', round(adjusted_rand_score(target, label_km), 4))
print('Informasi Hasil:', np.bincount(label_gmm).tolist())
print('Hasil Cek:', np.bincount(label_km).tolist())
print('Nilai Keluaran:', np.round(gmm.predict_proba(X_scaled[:5]), 3))
assert np.isfinite(tabel[['AIC', 'BIC']].to_numpy()).all()
assert len(label_gmm) == len(target)
print('Cek Hasil:')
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

import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score

data_set, kumpulan_final = make_blobs(n_samples=480, centers=3, n_features=3,
                       cluster_std=0.78, random_state=641)
data_set[:, 1] = data_set[:, 1] * 0.55 + 0.35 * data_set[:, 0]
prediksi_temp = StandardScaler().fit_transform(data_set)
latih_final = []
tabel_akhir = {}
for berkas_set in [2, 3, 4, 5, 6]:
    info_akhir = GaussianMixture(n_components=berkas_set, covariance_type='full',
                               n_init=3, reg_covar=1e-5, random_state=641)
    info_akhir.fit(prediksi_temp)
    tabel_akhir[berkas_set] = info_akhir
    latih_final.append({'komponen': berkas_set, 'AIC': info_akhir.aic(prediksi_temp),
                  'BIC': info_akhir.bic(prediksi_temp), 'log_likelihood': info_akhir.score(prediksi_temp)})
info_proses = pd.DataFrame(latih_final)
bobot_proses = int(info_proses.loc[info_proses['BIC'].idxmin(), 'komponen'])
hasil_olah = tabel_akhir[bobot_proses]
berkas_mhs = hasil_olah.predict(prediksi_temp)
kumpulan_temp = KMeans(n_clusters=bobot_proses, n_init=15, random_state=641)
tabel_olah = kumpulan_temp.fit_predict(prediksi_temp)
print('=== GAUSSIAN MIXTURE DAN K-MEANS ===')
print('Jumlah observasi:', len(prediksi_temp), '| dimensi:', prediksi_temp.shape[1])
print('AIC/BIC untuk beberapa jumlah komponen:\n', info_proses.round(2).to_string(index=False))
print('Jumlah komponen terpilih memakai BIC:', bobot_proses)
print('Silhouette GMM:', round(silhouette_score(prediksi_temp, berkas_mhs), 4))
print('Silhouette KMeans:', round(silhouette_score(prediksi_temp, tabel_olah), 4))
print('ARI GMM terhadap label asal:', round(adjusted_rand_score(kumpulan_final, berkas_mhs), 4))
print('ARI KMeans terhadap label asal:', round(adjusted_rand_score(kumpulan_final, tabel_olah), 4))
print('Ukuran cluster GMM:', np.bincount(berkas_mhs).tolist())
print('Ukuran cluster KMeans:', np.bincount(tabel_olah).tolist())
print('Probabilitas keanggotaan lima data:\n', np.round(hasil_olah.predict_proba(prediksi_temp[:5]), 3))
assert np.isfinite(info_proses[['AIC', 'BIC']].to_numpy()).all()
assert len(berkas_mhs) == len(kumpulan_final)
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

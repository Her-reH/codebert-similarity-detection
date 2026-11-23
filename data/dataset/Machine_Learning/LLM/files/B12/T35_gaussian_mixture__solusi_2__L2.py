import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score


def kumpulan_temp():
    data_set, bobot_proses = make_blobs(n_samples=560, centers=3, n_features=3,
                           cluster_std=0.92, random_state=677)
    data_set[:, 1] = data_set[:, 1] * 0.72 + 0.35 * data_set[:, 0]
    prediksi_temp = StandardScaler().fit_transform(data_set)
    info_proses = []
    latih_final = {}
    for berkas_mhs in [2, 3, 4, 5, 6]:
        info_akhir = GaussianMixture(n_components=berkas_mhs, covariance_type='full',
                                   n_init=3, reg_covar=1e-5, random_state=677)
        info_akhir.fit(prediksi_temp)
        latih_final[berkas_mhs] = info_akhir
        info_proses.append({'komponen': berkas_mhs, 'AIC': info_akhir.aic(prediksi_temp),
                      'BIC': info_akhir.bic(prediksi_temp), 'log_likelihood': info_akhir.score(prediksi_temp)})
    kumpulan_final = pd.DataFrame(info_proses)
    skor_utama = int(kumpulan_final.loc[kumpulan_final['BIC'].idxmin(), 'komponen'])
    hasil_olah = latih_final[skor_utama]
    tabel_olah = hasil_olah.predict(prediksi_temp)
    berkas_set = KMeans(n_clusters=skor_utama, n_init=15, random_state=677)
    tabel_akhir = berkas_set.fit_predict(prediksi_temp)
    print('=== GAUSSIAN MIXTURE DAN K-MEANS ===')
    print('Jumlah observasi:', len(prediksi_temp), '| dimensi:', prediksi_temp.shape[1])
    print('AIC/BIC untuk beberapa jumlah komponen:\n', kumpulan_final.round(2).to_string(index=False))
    print('Jumlah komponen terpilih memakai BIC:', skor_utama)
    print('Silhouette GMM:', round(silhouette_score(prediksi_temp, tabel_olah), 4))
    print('Silhouette KMeans:', round(silhouette_score(prediksi_temp, tabel_akhir), 4))
    print('ARI GMM terhadap label asal:', round(adjusted_rand_score(bobot_proses, tabel_olah), 4))
    print('ARI KMeans terhadap label asal:', round(adjusted_rand_score(bobot_proses, tabel_akhir), 4))
    print('Ukuran cluster GMM:', np.bincount(tabel_olah).tolist())
    print('Ukuran cluster KMeans:', np.bincount(tabel_akhir).tolist())
    print('Probabilitas keanggotaan lima data:\n', np.round(hasil_olah.predict_proba(prediksi_temp[:5]), 3))
    assert np.isfinite(kumpulan_final[['AIC', 'BIC']].to_numpy()).all()
    assert len(tabel_olah) == len(bobot_proses)
    print('Pemilihan model campuran Gaussian selesai.')

if __name__ == "__main__":
    kumpulan_temp()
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

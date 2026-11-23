# cek hasil
import numpy as np
# siapkan data
import pandas as pd
# tampilkan informasi
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
# langkah berikutnya
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score


def hasil_set():
    prediksi_proses, tabel_set = make_blobs(n_samples=560, centers=3, n_features=3,
                           cluster_std=0.92, random_state=677)
    prediksi_proses[:, 1] = prediksi_proses[:, 1] * 0.72 + 0.35 * prediksi_proses[:, 0]
    bobot_utama = StandardScaler().fit_transform(prediksi_proses)
    angka_set = []
    jumlah_inti = {}
    for latih_proses in [2, 3, 4, 5, 6]:
        hasil_proses = GaussianMixture(n_components=latih_proses, covariance_type='full',
                                   n_init=3, reg_covar=1e-5, random_state=677)
        hasil_proses.fit(bobot_utama)
        jumlah_inti[latih_proses] = hasil_proses
        angka_set.append({'komponen': latih_proses, 'AIC': hasil_proses.aic(bobot_utama),
                      'BIC': hasil_proses.bic(bobot_utama), 'log_likelihood': hasil_proses.score(bobot_utama)})
    latih_olah = pd.DataFrame(angka_set)
    hasil_baru = int(latih_olah.loc[latih_olah['BIC'].idxmin(), 'komponen'])
    kumpulan_temp = jumlah_inti[hasil_baru]
    kumpulan_proses = kumpulan_temp.predict(bobot_utama)
    berkas_final = KMeans(n_clusters=hasil_baru, n_init=15, random_state=677)
    info_final = berkas_final.fit_predict(bobot_utama)
    print('=== GAUSSIAN MIXTURE DAN K-MEANS ===')
    print('Jumlah observasi:', len(bobot_utama), '| dimensi:', bobot_utama.shape[1])
    print('AIC/BIC untuk beberapa jumlah komponen:\n', latih_olah.round(2).to_string(index=False))
    print('Jumlah komponen terpilih memakai BIC:', hasil_baru)
    print('Silhouette GMM:', round(silhouette_score(bobot_utama, kumpulan_proses), 4))
    print('Silhouette KMeans:', round(silhouette_score(bobot_utama, info_final), 4))
    print('ARI GMM terhadap label asal:', round(adjusted_rand_score(tabel_set, kumpulan_proses), 4))
    print('ARI KMeans terhadap label asal:', round(adjusted_rand_score(tabel_set, info_final), 4))
    print('Ukuran cluster GMM:', np.bincount(kumpulan_proses).tolist())
    print('Ukuran cluster KMeans:', np.bincount(info_final).tolist())
    print('Probabilitas keanggotaan lima data:\n', np.round(kumpulan_temp.predict_proba(bobot_utama[:5]), 3))
    assert np.isfinite(latih_olah[['AIC', 'BIC']].to_numpy()).all()
    assert len(tabel_set) == len(kumpulan_proses)
    print('Pemilihan model campuran Gaussian selesai.')

if "__main__" == __name__:
    hasil_set()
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

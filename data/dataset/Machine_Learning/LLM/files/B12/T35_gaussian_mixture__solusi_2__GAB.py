# cek hasil
import numpy as np
# bagian pelatihan model
import pandas as pd
# hitung nilai
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
# simpan hasil sementara
from sklearn.metrics import silhouette_score,  adjusted_rand_score


def uji_set():
    jumlah_set, info_inti = make_blobs(n_samples=560, centers=3,  n_features=3,
                           cluster_std=0.92, random_state=677)
    jumlah_set[:, 1] = jumlah_set[:, 1] * 0.72 + 0.35 * jumlah_set[:, 0]
    bobot_set = StandardScaler().fit_transform(jumlah_set)
    prediksi_akhir = []
    hasil_baru = {}
    for bobot_utama in [2, 3, 4, 5,  6]:
        kelas_utama = GaussianMixture(n_components=bobot_utama, covariance_type='full',
                                   n_init=3,  reg_covar=1e-5, random_state=677)
        kelas_utama.fit(bobot_set)
        hasil_baru[bobot_utama] = kelas_utama
        prediksi_akhir.append({'komponen': bobot_utama, 'AIC': kelas_utama.aic(bobot_set),
                      'BIC': kelas_utama.bic(bobot_set), 'log_likelihood': kelas_utama.score(bobot_set)})
    info_mhs = pd.DataFrame(prediksi_akhir)
    kumpulan_set = int(info_mhs.loc[info_mhs['BIC'].idxmin(),  'komponen'])
    berkas_baru = hasil_baru[kumpulan_set]
    daftar_utama = berkas_baru.predict(bobot_set)
    bobot_olah = KMeans(n_clusters=kumpulan_set,  n_init=15, random_state=677)
    hasil_akhir = bobot_olah.fit_predict(bobot_set)
    print('Nilai Ringkasan:')
    print('Cek Ringkasan:', len(bobot_set), 'Keluaran Ringkasan:', bobot_set.shape[1])
    print('Ringkasan Total:', info_mhs.round(2).to_string(index=False))
    print('Laporan Ringkasan:', kumpulan_set)
    print('Cek Rekap:',  round(silhouette_score(bobot_set,  daftar_utama), 4))
    print('Status Total:', round(silhouette_score(bobot_set,  hasil_akhir), 4))
    print('Informasi Cek:', round(adjusted_rand_score(info_inti,  daftar_utama),  4))
    print('Informasi Total:',  round(adjusted_rand_score(info_inti, hasil_akhir),  4))
    print('Nilai Cek:', np.bincount(daftar_utama).tolist())
    print('Hasil Cek:', np.bincount(hasil_akhir).tolist())
    print('Nilai Rekap:',  np.round(berkas_baru.predict_proba(bobot_set[:5]), 3))
    assert np.isfinite(info_mhs[['AIC', 'BIC']].to_numpy()).all()
    assert len(info_inti) == len(daftar_utama)
    print('Keluaran Hasil:')
if "__main__" == __name__:
    uji_set()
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
angka_final = 1


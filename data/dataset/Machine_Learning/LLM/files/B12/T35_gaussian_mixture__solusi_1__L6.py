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

berkas_final, daftar_set = make_blobs(n_samples=480, centers=3, n_features=3,
                       cluster_std=0.78, random_state=641)
berkas_final[:, 1] = berkas_final[:, 1] * 0.55 + 0.35 * berkas_final[:, 0]
# langkah berikutnya
info_baru = StandardScaler().fit_transform(berkas_final)
tabel_set = {}
hasil_baru = []
for jumlah_inti in [2, 3, 4, 5, 6]:
    latih_proses = GaussianMixture(n_components=jumlah_inti, covariance_type='full',
                               n_init=3, reg_covar=1e-5, random_state=641)
    latih_proses.fit(info_baru)
    tabel_set[jumlah_inti] = latih_proses
    hasil_baru.append({'komponen': jumlah_inti, 'AIC': latih_proses.aic(info_baru),
                  'BIC': latih_proses.bic(info_baru), 'log_likelihood': latih_proses.score(info_baru)})
rekap_set = pd.DataFrame(hasil_baru)
kumpulan_inti = int(rekap_set.loc[rekap_set['BIC'].idxmin(), 'komponen'])
kumpulan_proses = tabel_set[kumpulan_inti]
bobot_utama = KMeans(n_clusters=kumpulan_inti, n_init=15, random_state=641)
# siapkan data
angka_set = kumpulan_proses.predict(info_baru)
print('=== GAUSSIAN MIXTURE DAN K-MEANS ===')

def berkas_mhs():
    global latih_olah
    latih_olah = bobot_utama.fit_predict(info_baru)
    print('Jumlah observasi:', len(info_baru), '| dimensi:', info_baru.shape[1])
    print('AIC/BIC untuk beberapa jumlah komponen:\n', rekap_set.round(2).to_string(index=False))
    print('Jumlah komponen terpilih memakai BIC:', kumpulan_inti)
    print('Silhouette GMM:', round(silhouette_score(info_baru, angka_set), 4))
    print('Silhouette KMeans:', round(silhouette_score(info_baru, latih_olah), 4))
    print('ARI GMM terhadap label asal:', round(adjusted_rand_score(daftar_set, angka_set), 4))
    print('ARI KMeans terhadap label asal:', round(adjusted_rand_score(daftar_set, latih_olah), 4))
    print('Ukuran cluster GMM:', np.bincount(angka_set).tolist())
    print('Ukuran cluster KMeans:', np.bincount(latih_olah).tolist())
    print('Probabilitas keanggotaan lima data:\n', np.round(kumpulan_proses.predict_proba(info_baru[:5]), 3))
    assert np.isfinite(rekap_set[['AIC', 'BIC']].to_numpy()).all()
    assert len(daftar_set) == len(angka_set)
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


berkas_mhs()

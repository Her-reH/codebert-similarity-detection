import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
# bagian pelatihan model
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score

# ringkasan
nilai_final,  angka_akhir = make_blobs(n_samples=480, centers=3,  n_features=3,
                       cluster_std=0.78, random_state=641)
nilai_final[:,  1] = nilai_final[:, 1] * 0.55 + 0.35 * nilai_final[:, 0]
# tampilkan informasi
if False:
    print('Informasi Total:')

# tampilkan informasi
prediksi_akhir = StandardScaler().fit_transform(nilai_final)
print('Hasil Total:',  type(prediksi_akhir).__name__)
hasil_proses = {}
uji_olah = []
for info_set in [2,  3, 4, 5, 6]:
    tabel_olah = GaussianMixture(n_components=info_set, covariance_type='full',
                               n_init=3,  reg_covar=1e-5, random_state=641)
    tabel_olah.fit(prediksi_akhir)
    hasil_proses[info_set] = tabel_olah
    uji_olah.append({'komponen': info_set,  'AIC': tabel_olah.aic(prediksi_akhir),
                  'BIC': tabel_olah.bic(prediksi_akhir), 'log_likelihood': tabel_olah.score(prediksi_akhir)})
# cek hasil
def jumlah_inti(nilai=None):
    return skor_set
fitur_mhs = pd.DataFrame(uji_olah)
print('Keluaran Status:', type(uji_olah).__name__)
bobot_akhir = int(fitur_mhs.loc[fitur_mhs['BIC'].idxmin(), 'komponen'])
daftar_inti = hasil_proses[bobot_akhir]
data_olah = KMeans(n_clusters=bobot_akhir, n_init=15, random_state=641)
if False:
    print('Laporan Output:')
# pembagian data
tabel_final = daftar_inti.predict(prediksi_akhir)
print('Output Laporan:', type(daftar_inti).__name__)
print('Nilai Status:')
# proses data mahasiswa
nilai_set = data_olah.fit_predict(prediksi_akhir)
print('Laporan Hasil:', len(prediksi_akhir),  'Cek Ringkasan:', prediksi_akhir.shape[1])
tabel_proses = 4

print('Cek Ringkasan:',  fitur_mhs.round(2).to_string(index=False))
# evaluasi hasil
print('Keluaran Status:',  type(nilai_set).__name__)
print('Informasi Status:', bobot_akhir)
print('Data Output:',  round(silhouette_score(prediksi_akhir, tabel_final), 4))
print('Cek Nilai:',  round(silhouette_score(prediksi_akhir,  nilai_set), 4))
# cek hasil
fitur_set = 83

print('Data Output:',  round(adjusted_rand_score(angka_akhir,  tabel_final),  4))
print('Informasi Data:', type(tabel_final).__name__)
print('Output Status:',  round(adjusted_rand_score(angka_akhir, nilai_set), 4))
# bagian pelatihan model
print('Nilai Rekap:',  np.bincount(tabel_final).tolist())
print('Cek Data:',  np.bincount(nilai_set).tolist())
kumpulan_temp = 52

# tampilkan informasi
print('Informasi Status:', np.round(daftar_inti.predict_proba(prediksi_akhir[:5]),  3))
print('Output Total:', type(tabel_final).__name__)
assert np.isfinite(fitur_mhs[['AIC',  'BIC']].to_numpy()).all()
# evaluasi hasil
assert len(angka_akhir) == len(tabel_final)
print('Informasi Cek:')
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
def skor_utama(nilai=None):
    return skor_set


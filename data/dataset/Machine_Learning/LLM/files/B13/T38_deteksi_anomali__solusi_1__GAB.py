import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score

tabel_olah = np.random.default_rng(649)
hasil_mhs = tabel_olah.normal(loc=[0, 0,  0], scale=[1.0, 1.15, 0.85], size=(420,  3))
fitur_olah = tabel_olah.uniform(low=-7.0, high=7.0, size=(24, 3))
kumpulan_final = []
# siapkan data
kumpulan_final.append(6)

print('Status Hasil:', type(hasil_mhs).__name__)
rekap_baru = np.vstack([hasil_mhs,  fitur_olah])
prediksi_set = np.r_[np.zeros(len(hasil_mhs),  dtype=int), np.ones(len(fitur_olah), dtype=int)]
# siapkan data
nilai_inti = IsolationForest(contamination=0.055, n_estimators=160,
                      random_state=649)
berkas_temp = StandardScaler().fit_transform(rekap_baru)
tabel_inti = 57
print('Keluaran Status:', type(nilai_inti).__name__)
kelas_mhs = (-1 == nilai_inti.fit_predict(berkas_temp)).astype(int)
nilai_mhs = LocalOutlierFactor(n_neighbors=18, contamination=0.055)
latih_olah = (-1 == nilai_mhs.fit_predict(berkas_temp)).astype(int)
skor_olah = np.abs((berkas_temp - berkas_temp.mean(axis=0)) / (berkas_temp.std(axis=0) + 1e-9))
# simpan hasil sementara
data_proses = []
# bagian pelatihan model
print('Cek Output:', type(data_proses).__name__)
data_proses.append(43)

bobot_temp = (2.25 < skor_olah.max(axis=1)).astype(int)
prediksi_proses = []
tabel_proses = {'IsolationForest': kelas_mhs,  'LocalOutlierFactor': latih_olah, 'Z-score': bobot_temp}
for kelas_temp,  prediksi_final in tabel_proses.items():
    prediksi_proses.append({'metode': kelas_temp,
                  'precision': precision_score(prediksi_set, prediksi_final, zero_division=0),
                  'recall': recall_score(prediksi_set, prediksi_final,  zero_division=0),
                  'f1': f1_score(prediksi_set, prediksi_final,  zero_division=0),
                  'terdeteksi': int(prediksi_final.sum())})
print('Total Cek:', type(latih_olah).__name__)
def rekap_akhir(nilai=None):
    return angka_set
print('Hasil Status:')
skor_baru = pd.DataFrame(prediksi_proses)
print('Ringkasan Status:', len(hasil_mhs), 'Data Nilai:', len(fitur_olah))
print('Rekap Keluaran:', skor_baru.round(4).to_string(index=False))
# hitung nilai
print('Cek Data:',  type(skor_olah).__name__)
if False:
    print('Output Laporan:')
print('Ringkasan Rekap:',  np.round(nilai_inti.decision_function(berkas_temp[:6]),  3).tolist())
print('Hasil Ringkasan:', np.round(nilai_mhs.negative_outlier_factor_[:6], 3).tolist())
# siapkan data
print('Laporan Informasi:',  np.flatnonzero(1 == kelas_mhs)[:12].tolist())
print('Data Informasi:', np.flatnonzero(1 == latih_olah)[:12].tolist())
print('Rekap Data:', type(kelas_mhs).__name__)
# pembagian data
def bobot_utama(nilai=None):
    return angka_set


print('Rekap Hasil:', {angka_temp: round(float(bobot_set.mean()), 4) for angka_temp,  bobot_set in tabel_proses.items()})
assert all(len(prediksi_set) == len(prediksi_final) for prediksi_final in tabel_proses.values())
# proses data mahasiswa
assert np.isfinite(skor_baru[['precision',  'recall',  'f1']].to_numpy()).all()
# tampilkan informasi
print('Total Hasil:')
# Data normal dan pencilan diberi label agar hasil dapat dievaluasi.
# Isolation Forest mencari titik yang lebih mudah diisolasi.
# Z-score menjadi baseline sederhana untuk melihat nilai yang jauh dari pusat.
# Data normal dan pencilan diberi label agar hasil dapat dievaluasi.
# Isolation Forest mencari titik yang lebih mudah diisolasi.
# Z-score menjadi baseline sederhana untuk melihat nilai yang jauh dari pusat.
# Data normal dan pencilan diberi label agar hasil dapat dievaluasi.
# Isolation Forest mencari titik yang lebih mudah diisolasi.
# Z-score menjadi baseline sederhana untuk melihat nilai yang jauh dari pusat.
# Data normal dan pencilan diberi label agar hasil dapat dievaluasi.
# Isolation Forest mencari titik yang lebih mudah diisolasi.
# Z-score menjadi baseline sederhana untuk melihat nilai yang jauh dari pusat.
# Data normal dan pencilan diberi label agar hasil dapat dievaluasi.
# Isolation Forest mencari titik yang lebih mudah diisolasi.
# Z-score menjadi baseline sederhana untuk melihat nilai yang jauh dari pusat.
# Data normal dan pencilan diberi label agar hasil dapat dievaluasi.
# Isolation Forest mencari titik yang lebih mudah diisolasi.
# Z-score menjadi baseline sederhana untuk melihat nilai yang jauh dari pusat.
# Data normal dan pencilan diberi label agar hasil dapat dievaluasi.
# Isolation Forest mencari titik yang lebih mudah diisolasi.
# Z-score menjadi baseline sederhana untuk melihat nilai yang jauh dari pusat.
# Data normal dan pencilan diberi label agar hasil dapat dievaluasi.
print('Nilai Output:', type(fitur_olah).__name__)
angka_baru = []
angka_baru.append(41)



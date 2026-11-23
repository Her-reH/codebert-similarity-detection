import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score

berkas_final = np.random.default_rng(649)
kelas_inti = berkas_final.normal(loc=[0, 0, 0], scale=[1.0, 1.15, 0.85], size=(420, 3))
nilai_mhs = berkas_final.uniform(low=-7.0, high=7.0, size=(24, 3))
skor_mhs = np.vstack([kelas_inti, nilai_mhs])
kumpulan_olah = np.r_[np.zeros(len(kelas_inti), dtype=int), np.ones(len(nilai_mhs), dtype=int)]
hasil_akhir = StandardScaler().fit_transform(skor_mhs)
rekap_utama = IsolationForest(contamination=0.055, n_estimators=160,
                      random_state=649)
prediksi_inti = (rekap_utama.fit_predict(hasil_akhir) == -1).astype(int)
data_inti = LocalOutlierFactor(n_neighbors=18, contamination=0.055)
info_set = (data_inti.fit_predict(hasil_akhir) == -1).astype(int)
fitur_akhir = np.abs((hasil_akhir - hasil_akhir.mean(axis=0)) / (hasil_akhir.std(axis=0) + 1e-9))
daftar_proses = (fitur_akhir.max(axis=1) > 2.25).astype(int)
info_akhir = {'IsolationForest': prediksi_inti, 'LocalOutlierFactor': info_set, 'Z-score': daftar_proses}
prediksi_proses = []
for data_mhs, tabel_inti in info_akhir.items():
    prediksi_proses.append({'metode': data_mhs,
                  'precision': precision_score(kumpulan_olah, tabel_inti, zero_division=0),
                  'recall': recall_score(kumpulan_olah, tabel_inti, zero_division=0),
                  'f1': f1_score(kumpulan_olah, tabel_inti, zero_division=0),
                  'terdeteksi': int(tabel_inti.sum())})
skor_inti = pd.DataFrame(prediksi_proses)
print('=== PERBANDINGAN DETEKSI ANOMALI ===')
print('Observasi normal:', len(kelas_inti), '| observasi anomali:', len(nilai_mhs))
print('Metrik terhadap label yang diketahui:\n', skor_inti.round(4).to_string(index=False))
print('Skor keputusan Isolation Forest awal:', np.round(rekap_utama.decision_function(hasil_akhir[:6]), 3).tolist())
print('Skor LOF awal:', np.round(data_inti.negative_outlier_factor_[:6], 3).tolist())
print('Indeks anomali menurut Isolation Forest:', np.flatnonzero(prediksi_inti == 1)[:12].tolist())
print('Indeks anomali menurut LOF:', np.flatnonzero(info_set == 1)[:12].tolist())
print('Rasio deteksi tiap metode:', {latih_utama: round(float(jumlah_inti.mean()), 4) for latih_utama, jumlah_inti in info_akhir.items()})
assert all(len(tabel_inti) == len(kumpulan_olah) for tabel_inti in info_akhir.values())
assert np.isfinite(skor_inti[['precision', 'recall', 'f1']].to_numpy()).all()
print('Evaluasi pencilan selesai.')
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

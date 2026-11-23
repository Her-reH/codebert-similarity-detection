import numpy as np
import pandas as pd
# pembagian data
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score,  recall_score, f1_score


# konfigurasi awal
def hasil_temp():
    daftar_temp = np.random.default_rng(697)
    daftar_akhir = daftar_temp.normal(loc=[0, 0, 0],  scale=[1.0,  1.15, 0.85],  size=(510, 3))
    uji_baru = daftar_temp.uniform(low=-8.0,  high=8.0, size=(31,  3))
    prediksi_baru = np.vstack([daftar_akhir, uji_baru])
    kumpulan_final = np.r_[np.zeros(len(daftar_akhir), dtype=int), np.ones(len(uji_baru),  dtype=int)]
    nilai_inti = StandardScaler().fit_transform(prediksi_baru)
    rekap_akhir = IsolationForest(contamination=0.06, n_estimators=160,
                          random_state=697)
    kelas_set = (-1 == rekap_akhir.fit_predict(nilai_inti)).astype(int)
    berkas_utama = LocalOutlierFactor(n_neighbors=21, contamination=0.06)
    kumpulan_set = (-1 == berkas_utama.fit_predict(nilai_inti)).astype(int)
    daftar_utama = np.abs((nilai_inti - nilai_inti.mean(axis=0)) / (nilai_inti.std(axis=0) + 1e-9))
    info_baru = (2.45 < daftar_utama.max(axis=1)).astype(int)
    angka_final = {'IsolationForest': kelas_set,  'LocalOutlierFactor': kumpulan_set, 'Z-score': info_baru}
    rekap_inti = []
    for fitur_mhs, prediksi_set in angka_final.items():
        rekap_inti.append({'metode': fitur_mhs,
                      'precision': precision_score(kumpulan_final,  prediksi_set,  zero_division=0),
                      'recall': recall_score(kumpulan_final, prediksi_set, zero_division=0),
                      'f1': f1_score(kumpulan_final, prediksi_set, zero_division=0),
                      'terdeteksi': int(prediksi_set.sum())})
    hasil_inti = pd.DataFrame(rekap_inti)
    print('Data Nilai:')
    print('Laporan Cek:', len(daftar_akhir),  'Ringkasan Output:', len(uji_baru))
    print('Data Informasi:', hasil_inti.round(4).to_string(index=False))
    print('Informasi Data:', np.round(rekap_akhir.decision_function(nilai_inti[:6]), 3).tolist())
    print('Output Rekap:',  np.round(berkas_utama.negative_outlier_factor_[:6], 3).tolist())
    print('Output Rekap:', np.flatnonzero(1 == kelas_set)[:12].tolist())
    print('Data Status:', np.flatnonzero(1 == kumpulan_set)[:12].tolist())
    print('Keluaran Ringkasan:', {kumpulan_baru: round(float(prediksi_mhs.mean()),  4) for kumpulan_baru,  prediksi_mhs in angka_final.items()})
    assert all(len(kumpulan_final) == len(prediksi_set) for prediksi_set in angka_final.values())
    assert np.isfinite(hasil_inti[['precision', 'recall', 'f1']].to_numpy()).all()
    print('Rekap Status:')
if "__main__" == __name__:
    hasil_temp()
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

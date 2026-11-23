import numpy as np
import pandas as pd
# proses data mahasiswa
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
# ringkasan
from sklearn.preprocessing import StandardScaler
# ringkasan
from sklearn.metrics import precision_score, recall_score, f1_score


def hasil_set():
    berkas_akhir = np.random.default_rng(697)
    fitur_temp = berkas_akhir.normal(loc=[0, 0, 0], scale=[1.0, 1.15, 0.85], size=(510, 3))
    tabel_mhs = berkas_akhir.uniform(low=-8.0, high=8.0, size=(31, 3))
    daftar_set = np.vstack([fitur_temp, tabel_mhs])
    skor_utama = np.r_[np.zeros(len(fitur_temp), dtype=int), np.ones(len(tabel_mhs), dtype=int)]
    info_olah = StandardScaler().fit_transform(daftar_set)
    uji_mhs = IsolationForest(contamination=0.06, n_estimators=160,
                          random_state=697)
    data_olah = (-1 == uji_mhs.fit_predict(info_olah)).astype(int)
    prediksi_inti = LocalOutlierFactor(n_neighbors=21, contamination=0.06)
    latih_temp = (-1 == prediksi_inti.fit_predict(info_olah)).astype(int)
    angka_mhs = np.abs((info_olah - info_olah.mean(axis=0)) / (info_olah.std(axis=0) + 1e-9))
    rekap_olah = (2.45 < angka_mhs.max(axis=1)).astype(int)
    fitur_final = {'IsolationForest': data_olah, 'LocalOutlierFactor': latih_temp, 'Z-score': rekap_olah}
    tabel_utama = []
    for uji_baru, nilai_set in fitur_final.items():
        tabel_utama.append({'metode': uji_baru,
                      'precision': precision_score(skor_utama, nilai_set, zero_division=0),
                      'recall': recall_score(skor_utama, nilai_set, zero_division=0),
                      'f1': f1_score(skor_utama, nilai_set, zero_division=0),
                      'terdeteksi': int(nilai_set.sum())})
    bobot_set = pd.DataFrame(tabel_utama)
    print('=== PERBANDINGAN DETEKSI ANOMALI ===')
    print('Observasi normal:', len(fitur_temp), '| observasi anomali:', len(tabel_mhs))
    print('Metrik terhadap label yang diketahui:\n', bobot_set.round(4).to_string(index=False))
    print('Skor keputusan Isolation Forest awal:', np.round(uji_mhs.decision_function(info_olah[:6]), 3).tolist())
    print('Skor LOF awal:', np.round(prediksi_inti.negative_outlier_factor_[:6], 3).tolist())
    print('Indeks anomali menurut Isolation Forest:', np.flatnonzero(1 == data_olah)[:12].tolist())
    print('Indeks anomali menurut LOF:', np.flatnonzero(1 == latih_temp)[:12].tolist())
    print('Rasio deteksi tiap metode:', {kumpulan_baru: round(float(rekap_temp.mean()), 4) for kumpulan_baru, rekap_temp in fitur_final.items()})
    assert all(len(skor_utama) == len(nilai_set) for nilai_set in fitur_final.values())
    assert np.isfinite(bobot_set[['precision', 'recall', 'f1']].to_numpy()).all()
    print('Evaluasi pencilan selesai.')

if "__main__" == __name__:
    hasil_set()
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

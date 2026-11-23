from sklearn.metrics import f1_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import LocalOutlierFactor
from sklearn.metrics import precision_score
import numpy as np
from sklearn.ensemble import IsolationForest
import pandas as pd
from sklearn.metrics import recall_score

def jalankan_eksperimen():
    rng = np.random.default_rng(697)
    normal = rng.normal(loc=[0, 0, 0], scale=[1.0, 1.15, 0.85], size=(510, 3))
    anomali = rng.uniform(low=-8.0, high=8.0, size=(31, 3))
    X = np.vstack([normal, anomali])
    actual = np.r_[np.zeros(len(normal), dtype=int), np.ones(len(anomali), dtype=int)]
    X_scaled = StandardScaler().fit_transform(X)
    iso = IsolationForest(contamination=0.06, n_estimators=160,
                          random_state=697)
    iso_label = (-1 == iso.fit_predict(X_scaled)).astype(int)
    lof = LocalOutlierFactor(n_neighbors=21, contamination=0.06)
    lof_label = (-1 == lof.fit_predict(X_scaled)).astype(int)
    z_score = np.abs((X_scaled - X_scaled.mean(axis=0)) / (X_scaled.std(axis=0) + 1e-9))
    z_label = (2.45 < z_score.max(axis=1)).astype(int)
    metode = {'IsolationForest': iso_label, 'LocalOutlierFactor': lof_label, 'Z-score': z_label}
    baris = []
    for nama, prediction in metode.items():
        baris.append({'metode': nama,
                      'precision': precision_score(actual, prediction, zero_division=0),
                      'recall': recall_score(actual, prediction, zero_division=0),
                      'f1': f1_score(actual, prediction, zero_division=0),
                      'terdeteksi': int(prediction.sum())})
    tabel = pd.DataFrame(baris)
    print('=== PERBANDINGAN DETEKSI ANOMALI ===')
    print('Observasi normal:', len(normal), '| observasi anomali:', len(anomali))
    print('Metrik terhadap label yang diketahui:\n', tabel.round(4).to_string(index=False))
    print('Skor keputusan Isolation Forest awal:', np.round(iso.decision_function(X_scaled[:6]), 3).tolist())
    print('Skor LOF awal:', np.round(lof.negative_outlier_factor_[:6], 3).tolist())
    print('Indeks anomali menurut Isolation Forest:', np.flatnonzero(1 == iso_label)[:12].tolist())
    print('Indeks anomali menurut LOF:', np.flatnonzero(1 == lof_label)[:12].tolist())
    print('Rasio deteksi tiap metode:', {k: round(float(v.mean()), 4) for k, v in metode.items()})
    assert all(len(actual) == len(prediction) for prediction in metode.values())
    assert np.isfinite(tabel[['precision', 'recall', 'f1']].to_numpy()).all()
    print('Evaluasi pencilan selesai.')

if "__main__" == __name__:
    jalankan_eksperimen()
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

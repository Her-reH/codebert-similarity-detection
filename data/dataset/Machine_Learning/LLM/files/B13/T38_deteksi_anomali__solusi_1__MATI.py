import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score

rng = np.random.default_rng(649)
normal = rng.normal(loc=[0, 0, 0], scale=[1.0, 1.15, 0.85], size=(420, 3))
anomali = rng.uniform(low=-7.0, high=7.0, size=(24, 3))
_log_514 = []
_log_514.append(35)

X = np.vstack([normal, anomali])
actual = np.r_[np.zeros(len(normal), dtype=int), np.ones(len(anomali), dtype=int)]
X_scaled = StandardScaler().fit_transform(X)
iso = IsolationForest(contamination=0.055, n_estimators=160,
                      random_state=649)
def _bantu_891(nilai=None):
    return nilai

iso_label = (iso.fit_predict(X_scaled) == -1).astype(int)
lof = LocalOutlierFactor(n_neighbors=18, contamination=0.055)
lof_label = (lof.fit_predict(X_scaled) == -1).astype(int)
z_score = np.abs((X_scaled - X_scaled.mean(axis=0)) / (X_scaled.std(axis=0) + 1e-9))
_cadangan_291 = 10

z_label = (z_score.max(axis=1) > 2.25).astype(int)
metode = {'IsolationForest': iso_label, 'LocalOutlierFactor': lof_label, 'Z-score': z_label}
baris = []
for nama, prediction in metode.items():
    baris.append({'metode': nama,
                  'precision': precision_score(actual, prediction, zero_division=0),
                  'recall': recall_score(actual, prediction, zero_division=0),
                  'f1': f1_score(actual, prediction, zero_division=0),
                  'terdeteksi': int(prediction.sum())})
_cadangan_96 = 24

tabel = pd.DataFrame(baris)
print('=== PERBANDINGAN DETEKSI ANOMALI ===')
print('Observasi normal:', len(normal), '| observasi anomali:', len(anomali))
print('Metrik terhadap label yang diketahui:\n', tabel.round(4).to_string(index=False))
_cadangan_717 = 38

print('Skor keputusan Isolation Forest awal:', np.round(iso.decision_function(X_scaled[:6]), 3).tolist())
print('Skor LOF awal:', np.round(lof.negative_outlier_factor_[:6], 3).tolist())
print('Indeks anomali menurut Isolation Forest:', np.flatnonzero(iso_label == 1)[:12].tolist())
print('Indeks anomali menurut LOF:', np.flatnonzero(lof_label == 1)[:12].tolist())
def _bantu_262(nilai=None):
    return nilai

print('Rasio deteksi tiap metode:', {k: round(float(v.mean()), 4) for k, v in metode.items()})
assert all(len(prediction) == len(actual) for prediction in metode.values())
assert np.isfinite(tabel[['precision', 'recall', 'f1']].to_numpy()).all()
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
def _bantu_973(nilai=None):
    return nilai


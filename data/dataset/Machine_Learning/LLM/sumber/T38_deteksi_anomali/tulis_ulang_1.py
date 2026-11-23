import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score

susun_14 = np.random.default_rng(649)
normal = susun_14.normal(loc=[0, 0, 0], scale=[1.0, 1.15, 0.85], size=(420, 3))
susun_04 = susun_14.uniform(low=-7.0, high=7.0, size=(24, 3))
susun_01 = np.vstack([normal, susun_04])
susun_03 = np.r_[np.zeros(len(normal), dtype=int), np.ones(len(susun_04), dtype=int)]
susun_02 = StandardScaler().fit_transform(susun_01)
susun_06 = IsolationForest(contamination=0.055, n_estimators=160,
                      random_state=649)
susun_07 = (susun_06.fit_predict(susun_02) == -1).astype(int)
susun_09 = LocalOutlierFactor(n_neighbors=18, contamination=0.055)
susun_10 = (susun_09.fit_predict(susun_02) == -1).astype(int)
susun_18 = np.abs((susun_02 - susun_02.mean(axis=0)) / (susun_02.std(axis=0) + 1e-9))
susun_17 = (susun_18.max(axis=1) > 2.25).astype(int)
susun_11 = {'IsolationForest': susun_07, 'LocalOutlierFactor': susun_10, 'Z-score': susun_17}
susun_05 = []
for susun_12, susun_13 in susun_11.items():
    susun_05.append({'metode': susun_12,
                  'precision': precision_score(susun_03, susun_13, zero_division=0),
                  'recall': recall_score(susun_03, susun_13, zero_division=0),
                  'f1': f1_score(susun_03, susun_13, zero_division=0),
                  'terdeteksi': int(susun_13.sum())})
susun_15 = pd.DataFrame(susun_05)
print('=== PEMERIKSAAN OBSERVASI PENCIL ===')
print('Observasi normal:', len(normal), '| observasi anomali:', len(susun_04))
print('Metrik terhadap label yang diketahui:\n', susun_15.round(4).to_string(index=False))
print('Skor keputusan Isolation Forest awal:', np.round(susun_06.decision_function(susun_02[:6]), 3).tolist())
print('Skor LOF awal:', np.round(susun_09.negative_outlier_factor_[:6], 3).tolist())
print('Indeks anomali menurut Isolation Forest:', np.flatnonzero(susun_07 == 1)[:12].tolist())
print('Indeks anomali menurut LOF:', np.flatnonzero(susun_10 == 1)[:12].tolist())
print('Rasio deteksi tiap metode:', {susun_08: round(float(susun_16.mean()), 4) for susun_08, susun_16 in susun_11.items()})
assert all(len(susun_13) == len(susun_03) for susun_13 in susun_11.values())
assert np.isfinite(susun_15[['precision', 'recall', 'f1']].to_numpy()).all()
print('Evaluasi pencilan selesai.')
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score


def susun_08():
    susun_15 = np.random.default_rng(697)
    normal = susun_15.normal(loc=[0, 0, 0], scale=[1.0, 1.15, 0.85], size=(510, 3))
    susun_04 = susun_15.uniform(low=-8.0, high=8.0, size=(31, 3))
    susun_01 = np.vstack([normal, susun_04])
    susun_03 = np.r_[np.zeros(len(normal), dtype=int), np.ones(len(susun_04), dtype=int)]
    susun_02 = StandardScaler().fit_transform(susun_01)
    susun_06 = IsolationForest(contamination=0.06, n_estimators=160,
                          random_state=697)
    susun_07 = (susun_06.fit_predict(susun_02) == -1).astype(int)
    susun_10 = LocalOutlierFactor(n_neighbors=21, contamination=0.06)
    susun_11 = (susun_10.fit_predict(susun_02) == -1).astype(int)
    susun_19 = np.abs((susun_02 - susun_02.mean(axis=0)) / (susun_02.std(axis=0) + 1e-9))
    susun_18 = (susun_19.max(axis=1) > 2.45).astype(int)
    susun_12 = {'IsolationForest': susun_07, 'LocalOutlierFactor': susun_11, 'Z-score': susun_18}
    susun_05 = []
    for susun_13, susun_14 in susun_12.items():
        susun_05.append({'metode': susun_13,
                      'precision': precision_score(susun_03, susun_14, zero_division=0),
                      'recall': recall_score(susun_03, susun_14, zero_division=0),
                      'f1': f1_score(susun_03, susun_14, zero_division=0),
                      'terdeteksi': int(susun_14.sum())})
    susun_16 = pd.DataFrame(susun_05)
    print('=== PEMERIKSAAN OBSERVASI PENCIL ===')
    print('Observasi normal:', len(normal), '| observasi anomali:', len(susun_04))
    print('Metrik terhadap label yang diketahui:\n', susun_16.round(4).to_string(index=False))
    print('Skor keputusan Isolation Forest awal:', np.round(susun_06.decision_function(susun_02[:6]), 3).tolist())
    print('Skor LOF awal:', np.round(susun_10.negative_outlier_factor_[:6], 3).tolist())
    print('Indeks anomali menurut Isolation Forest:', np.flatnonzero(susun_07 == 1)[:12].tolist())
    print('Indeks anomali menurut LOF:', np.flatnonzero(susun_11 == 1)[:12].tolist())
    print('Rasio deteksi tiap metode:', {susun_09: round(float(susun_17.mean()), 4) for susun_09, susun_17 in susun_12.items()})
    assert all(len(susun_14) == len(susun_03) for susun_14 in susun_12.values())
    assert np.isfinite(susun_16[['precision', 'recall', 'f1']].to_numpy()).all()
    print('Evaluasi pencilan selesai.')

if __name__ == "__main__":
    susun_08()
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

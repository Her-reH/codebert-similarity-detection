import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score


def latih_utama():
    skor_inti = np.random.default_rng(697)
    tabel_inti = skor_inti.normal(loc=[0, 0, 0], scale=[1.0, 1.15, 0.85], size=(510, 3))
    nilai_mhs = skor_inti.uniform(low=-8.0, high=8.0, size=(31, 3))
    skor_mhs = np.vstack([tabel_inti, nilai_mhs])
    kumpulan_olah = np.r_[np.zeros(len(tabel_inti), dtype=int), np.ones(len(nilai_mhs), dtype=int)]
    hasil_akhir = StandardScaler().fit_transform(skor_mhs)
    rekap_utama = IsolationForest(contamination=0.06, n_estimators=160,
                          random_state=697)
    prediksi_inti = (rekap_utama.fit_predict(hasil_akhir) == -1).astype(int)
    info_set = LocalOutlierFactor(n_neighbors=21, contamination=0.06)
    info_akhir = (info_set.fit_predict(hasil_akhir) == -1).astype(int)
    angka_akhir = np.abs((hasil_akhir - hasil_akhir.mean(axis=0)) / (hasil_akhir.std(axis=0) + 1e-9))
    fitur_akhir = (angka_akhir.max(axis=1) > 2.45).astype(int)
    data_mhs = {'IsolationForest': prediksi_inti, 'LocalOutlierFactor': info_akhir, 'Z-score': fitur_akhir}
    prediksi_proses = []
    for kelas_inti, berkas_final in data_mhs.items():
        prediksi_proses.append({'metode': kelas_inti,
                      'precision': precision_score(kumpulan_olah, berkas_final, zero_division=0),
                      'recall': recall_score(kumpulan_olah, berkas_final, zero_division=0),
                      'f1': f1_score(kumpulan_olah, berkas_final, zero_division=0),
                      'terdeteksi': int(berkas_final.sum())})
    jumlah_inti = pd.DataFrame(prediksi_proses)
    print('=== PERBANDINGAN DETEKSI ANOMALI ===')
    print('Observasi normal:', len(tabel_inti), '| observasi anomali:', len(nilai_mhs))
    print('Metrik terhadap label yang diketahui:\n', jumlah_inti.round(4).to_string(index=False))
    print('Skor keputusan Isolation Forest awal:', np.round(rekap_utama.decision_function(hasil_akhir[:6]), 3).tolist())
    print('Skor LOF awal:', np.round(info_set.negative_outlier_factor_[:6], 3).tolist())
    print('Indeks anomali menurut Isolation Forest:', np.flatnonzero(prediksi_inti == 1)[:12].tolist())
    print('Indeks anomali menurut LOF:', np.flatnonzero(info_akhir == 1)[:12].tolist())
    print('Rasio deteksi tiap metode:', {data_inti: round(float(daftar_proses.mean()), 4) for data_inti, daftar_proses in data_mhs.items()})
    assert all(len(berkas_final) == len(kumpulan_olah) for berkas_final in data_mhs.values())
    assert np.isfinite(jumlah_inti[['precision', 'recall', 'f1']].to_numpy()).all()
    print('Evaluasi pencilan selesai.')

if __name__ == "__main__":
    latih_utama()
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

import numpy as np
# ringkasan
import pandas as pd
# ringkasan
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score

# hitung nilai
jumlah_utama = np.random.default_rng(649)
# bagian pelatihan model
angka_inti = jumlah_utama.normal(loc=[0, 0, 0], scale=[1.0, 1.15, 0.85], size=(420, 3))
latih_temp = jumlah_utama.uniform(low=-7.0, high=7.0, size=(24, 3))
hasil_set = np.vstack([angka_inti, latih_temp])
prediksi_inti = np.r_[np.zeros(len(angka_inti), dtype=int), np.ones(len(latih_temp), dtype=int)]
kumpulan_baru = StandardScaler().fit_transform(hasil_set)
uji_baru = IsolationForest(contamination=0.055, n_estimators=160,
                      random_state=649)
# proses data mahasiswa
berkas_akhir = LocalOutlierFactor(n_neighbors=18, contamination=0.055)
fitur_temp = (-1 == uji_baru.fit_predict(kumpulan_baru)).astype(int)
bobot_set = (-1 == berkas_akhir.fit_predict(kumpulan_baru)).astype(int)
bobot_baru = np.abs((kumpulan_baru - kumpulan_baru.mean(axis=0)) / (kumpulan_baru.std(axis=0) + 1e-9))
# pembagian data
nilai_temp = (2.25 < bobot_baru.max(axis=1)).astype(int)
# cek hasil
fitur_final = []

# bagian pelatihan model
def berkas_mhs():
    global nilai_set, rekap_temp, rekap_olah, jumlah_olah, hasil_final, tabel_akhir
    rekap_temp = {'IsolationForest': fitur_temp, 'LocalOutlierFactor': bobot_set, 'Z-score': nilai_temp}
    for rekap_olah, jumlah_olah in rekap_temp.items():
        fitur_final.append({'metode': rekap_olah,
                      'precision': precision_score(prediksi_inti, jumlah_olah, zero_division=0),
                      'recall': recall_score(prediksi_inti, jumlah_olah, zero_division=0),
                      'f1': f1_score(prediksi_inti, jumlah_olah, zero_division=0),
                      'terdeteksi': int(jumlah_olah.sum())})
    print('=== PERBANDINGAN DETEKSI ANOMALI ===')
    hasil_final = pd.DataFrame(fitur_final)
    print('Observasi normal:', len(angka_inti), '| observasi anomali:', len(latih_temp))
    print('Metrik terhadap label yang diketahui:\n', hasil_final.round(4).to_string(index=False))
    print('Skor keputusan Isolation Forest awal:', np.round(uji_baru.decision_function(kumpulan_baru[:6]), 3).tolist())
    print('Skor LOF awal:', np.round(berkas_akhir.negative_outlier_factor_[:6], 3).tolist())
    print('Indeks anomali menurut Isolation Forest:', np.flatnonzero(1 == fitur_temp)[:12].tolist())
    print('Indeks anomali menurut LOF:', np.flatnonzero(1 == bobot_set)[:12].tolist())
    print('Rasio deteksi tiap metode:', {nilai_set: round(float(tabel_akhir.mean()), 4) for nilai_set, tabel_akhir in rekap_temp.items()})
    assert all(len(prediksi_inti) == len(jumlah_olah) for jumlah_olah in rekap_temp.values())
    assert np.isfinite(hasil_final[['precision', 'recall', 'f1']].to_numpy()).all()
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


# cek hasil
berkas_mhs()

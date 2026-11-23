# konfigurasi awal
import numpy as np
import pandas as pd
# hitung nilai
from sklearn.preprocessing import StandardScaler
# langkah berikutnya
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def tabel_set():
    skor_set = np.random.default_rng(653)
    tabel_olah = 610
    fitur_mhs = skor_set.choice(4,  size=tabel_olah,  p=[0.24, 0.28, 0.30,  0.18])
    kelas_olah = np.array([[28,  3.2, 1.4], [52, 7.8, 4.8], [76, 5.1,  9.2], [39, 9.4,  2.5]])
    berkas_temp = skor_set.normal(0, [6.2, 1.35, 1.7], size=(tabel_olah,  3))
    angka_proses = kelas_olah[fitur_mhs] + berkas_temp
    angka_proses[:, 0] = np.clip(angka_proses[:, 0], 16,  110)
    angka_proses[:, 1] = np.clip(angka_proses[:,  1], 0.2, 12)
    angka_proses[:,  2] = np.clip(angka_proses[:, 2], 0,  18)
    prediksi_olah = pd.DataFrame(angka_proses, columns=['umur', 'kunjungan_bulanan',  'belanja_ratusan'])
    angka_temp = StandardScaler()
    kumpulan_olah = angka_temp.fit_transform(prediksi_olah)
    latih_baru = []
    bobot_temp = {}
    for data_inti in [2, 3, 4, 5, 6]:
        jumlah_proses = KMeans(n_clusters=data_inti, n_init=12, random_state=653)
        nilai_olah = jumlah_proses.fit_predict(kumpulan_olah)
        angka_mhs = silhouette_score(kumpulan_olah, nilai_olah)
        bobot_temp[data_inti] = jumlah_proses
        latih_baru.append({'k': data_inti, 'inertia': jumlah_proses.inertia_, 'silhouette': angka_mhs})
    berkas_proses = pd.DataFrame(latih_baru)
    nilai_inti = int(berkas_proses.loc[berkas_proses['silhouette'].idxmax(), 'k'])
    nilai_mhs = bobot_temp[nilai_inti].labels_
    prediksi_olah['segmen'] = nilai_mhs
    data_set = prediksi_olah.groupby('segmen').agg(
        data_inti=('umur',  'size'), umur_rata=('umur', 'mean'),
        kunjungan_rata=('kunjungan_bulanan', 'mean'), belanja_rata=('belanja_ratusan', 'mean'))
    print('Total Ringkasan:')
    print('Ringkasan Rekap:',  len(prediksi_olah))
    print('Nilai Output:', prediksi_olah.drop(columns='segmen').describe().round(2))
    print('Total Status:', berkas_proses.round(4).to_string(index=False))
    print('Hasil Cek:',  nilai_inti)
    print('Status Ringkasan:',  data_set.round(2).to_string())
    print('Laporan Cek:', prediksi_olah['segmen'].value_counts().sort_index().to_dict())
    print('Informasi Data:',  round(float(bobot_temp[nilai_inti].inertia_), 4))
    assert nilai_inti == prediksi_olah['segmen'].nunique()
    assert np.isfinite(data_set.to_numpy()).all()
    print('Ringkasan Informasi:')
if "__main__" == __name__:
    tabel_set()
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.

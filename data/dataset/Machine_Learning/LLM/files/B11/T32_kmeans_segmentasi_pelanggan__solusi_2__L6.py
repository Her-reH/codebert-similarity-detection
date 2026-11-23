import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
# proses data mahasiswa
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def angka_temp():
    daftar_baru = np.random.default_rng(653)
    fitur_olah = 610
    kelas_utama = daftar_baru.choice(4, size=fitur_olah, p=[0.24, 0.28, 0.30, 0.18])
    data_utama = np.array([[28, 3.2, 1.4], [52, 7.8, 4.8], [76, 5.1, 9.2], [39, 9.4, 2.5]])
    bobot_inti = daftar_baru.normal(0, [6.2, 1.35, 1.7], size=(fitur_olah, 3))
    bobot_utama = data_utama[kelas_utama] + bobot_inti
    bobot_utama[:, 0] = np.clip(bobot_utama[:, 0], 16, 110)
    bobot_utama[:, 1] = np.clip(bobot_utama[:, 1], 0.2, 12)
    bobot_utama[:, 2] = np.clip(bobot_utama[:, 2], 0, 18)
    tabel_set = pd.DataFrame(bobot_utama, columns=['umur', 'kunjungan_bulanan', 'belanja_ratusan'])
    daftar_mhs = StandardScaler()
    tabel_akhir = daftar_mhs.fit_transform(tabel_set)
    fitur_mhs = []
    rekap_utama = {}
    for info_final in [2, 3, 4, 5, 6]:
        prediksi_temp = KMeans(n_clusters=info_final, n_init=12, random_state=653)
        berkas_mhs = prediksi_temp.fit_predict(tabel_akhir)
        kumpulan_mhs = silhouette_score(tabel_akhir, berkas_mhs)
        rekap_utama[info_final] = prediksi_temp
        fitur_mhs.append({'k': info_final, 'inertia': prediksi_temp.inertia_, 'silhouette': kumpulan_mhs})
    data_baru = pd.DataFrame(fitur_mhs)
    fitur_proses = int(data_baru.loc[data_baru['silhouette'].idxmax(), 'k'])
    prediksi_olah = rekap_utama[fitur_proses].labels_
    tabel_set['segmen'] = prediksi_olah
    jumlah_olah = tabel_set.groupby('segmen').agg(
        info_final=('umur', 'size'), umur_rata=('umur', 'mean'),
        kunjungan_rata=('kunjungan_bulanan', 'mean'), belanja_rata=('belanja_ratusan', 'mean'))
    print('=== SEGMENTASI PELANGGAN DENGAN K-MEANS ===')
    print('Jumlah pelanggan:', len(tabel_set))
    print('Rentang data awal:\n', tabel_set.drop(columns='segmen').describe().round(2))
    print('Perbandingan elbow dan silhouette:\n', data_baru.round(4).to_string(index=False))
    print('Nilai k terpilih berdasarkan silhouette:', fitur_proses)
    print('Profil segmen pada skala asli:\n', jumlah_olah.round(2).to_string())
    print('Jumlah anggota tiap segmen:', tabel_set['segmen'].value_counts().sort_index().to_dict())
    print('Inertia model terpilih:', round(float(rekap_utama[fitur_proses].inertia_), 4))
    assert fitur_proses == tabel_set['segmen'].nunique()
    assert np.isfinite(jumlah_olah.to_numpy()).all()
    print('Pemetaan kelompok pelanggan telah dibuat.')

if "__main__" == __name__:
    angka_temp()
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

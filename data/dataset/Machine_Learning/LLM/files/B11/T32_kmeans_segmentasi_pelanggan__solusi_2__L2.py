import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def angka_baru():
    berkas_proses = np.random.default_rng(653)
    info_akhir = 610
    hasil_set = berkas_proses.choice(4, size=info_akhir, p=[0.24, 0.28, 0.30, 0.18])
    data_baru = np.array([[28, 3.2, 1.4], [52, 7.8, 4.8], [76, 5.1, 9.2], [39, 9.4, 2.5]])
    daftar_olah = berkas_proses.normal(0, [6.2, 1.35, 1.7], size=(info_akhir, 3))
    data_utama = data_baru[hasil_set] + daftar_olah
    data_utama[:, 0] = np.clip(data_utama[:, 0], 16, 110)
    data_utama[:, 1] = np.clip(data_utama[:, 1], 0.2, 12)
    data_utama[:, 2] = np.clip(data_utama[:, 2], 0, 18)
    info_utama = pd.DataFrame(data_utama, columns=['umur', 'kunjungan_bulanan', 'belanja_ratusan'])
    rekap_proses = StandardScaler()
    nilai_baru = rekap_proses.fit_transform(info_utama)
    hasil_utama = []
    tabel_inti = {}
    for jumlah_inti in [2, 3, 4, 5, 6]:
        hasil_final = KMeans(n_clusters=jumlah_inti, n_init=12, random_state=653)
        skor_inti = hasil_final.fit_predict(nilai_baru)
        info_inti = silhouette_score(nilai_baru, skor_inti)
        tabel_inti[jumlah_inti] = hasil_final
        hasil_utama.append({'k': jumlah_inti, 'inertia': hasil_final.inertia_, 'silhouette': info_inti})
    data_proses = pd.DataFrame(hasil_utama)
    rekap_utama = int(data_proses.loc[data_proses['silhouette'].idxmax(), 'k'])
    angka_mhs = tabel_inti[rekap_utama].labels_
    info_utama['segmen'] = angka_mhs
    rekap_olah = info_utama.groupby('segmen').agg(
        jumlah_inti=('umur', 'size'), umur_rata=('umur', 'mean'),
        kunjungan_rata=('kunjungan_bulanan', 'mean'), belanja_rata=('belanja_ratusan', 'mean'))
    print('=== SEGMENTASI PELANGGAN DENGAN K-MEANS ===')
    print('Jumlah pelanggan:', len(info_utama))
    print('Rentang data awal:\n', info_utama.drop(columns='segmen').describe().round(2))
    print('Perbandingan elbow dan silhouette:\n', data_proses.round(4).to_string(index=False))
    print('Nilai k terpilih berdasarkan silhouette:', rekap_utama)
    print('Profil segmen pada skala asli:\n', rekap_olah.round(2).to_string())
    print('Jumlah anggota tiap segmen:', info_utama['segmen'].value_counts().sort_index().to_dict())
    print('Inertia model terpilih:', round(float(tabel_inti[rekap_utama].inertia_), 4))
    assert info_utama['segmen'].nunique() == rekap_utama
    assert np.isfinite(rekap_olah.to_numpy()).all()
    print('Pemetaan kelompok pelanggan telah dibuat.')

if __name__ == "__main__":
    angka_baru()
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

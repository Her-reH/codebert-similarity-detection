import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def susun_03():
    susun_15 = np.random.default_rng(653)
    susun_20 = 610
    susun_17 = susun_15.choice(4, size=susun_20, p=[0.24, 0.28, 0.30, 0.18])
    susun_13 = np.array([[28, 3.2, 1.4], [52, 7.8, 4.8], [76, 5.1, 9.2], [39, 9.4, 2.5]])
    susun_10 = susun_15.normal(0, [6.2, 1.35, 1.7], size=(susun_20, 3))
    susun_02 = susun_13[susun_17] + susun_10
    susun_02[:, 0] = np.clip(susun_02[:, 0], 16, 110)
    susun_02[:, 1] = np.clip(susun_02[:, 1], 0.2, 12)
    susun_02[:, 2] = np.clip(susun_02[:, 2], 0, 18)
    susun_01 = pd.DataFrame(susun_02, columns=['umur', 'kunjungan_bulanan', 'belanja_ratusan'])
    susun_16 = StandardScaler()
    susun_18 = susun_16.fit_transform(susun_01)
    susun_14 = []
    susun_08 = {}
    for susun_04 in [2, 3, 4, 5, 6]:
        susun_07 = KMeans(n_clusters=susun_04, n_init=12, random_state=653)
        susun_05 = susun_07.fit_predict(susun_18)
        susun_09 = silhouette_score(susun_18, susun_05)
        susun_08[susun_04] = susun_07
        susun_14.append({'k': susun_04, 'inertia': susun_07.inertia_, 'silhouette': susun_09})
    susun_19 = pd.DataFrame(susun_14)
    susun_11 = int(susun_19.loc[susun_19['silhouette'].idxmax(), 'k'])
    susun_06 = susun_08[susun_11].labels_
    susun_01['segmen'] = susun_06
    susun_12 = susun_01.groupby('segmen').agg(
        susun_04=('umur', 'size'), umur_rata=('umur', 'mean'),
        kunjungan_rata=('kunjungan_bulanan', 'mean'), belanja_rata=('belanja_ratusan', 'mean'))
    print('=== PENGELOMPOKAN PROFIL KONSUMEN ===')
    print('Jumlah pelanggan:', len(susun_01))
    print('Rentang data awal:\n', susun_01.drop(columns='segmen').describe().round(2))
    print('Perbandingan elbow dan silhouette:\n', susun_19.round(4).to_string(index=False))
    print('Nilai k terpilih berdasarkan silhouette:', susun_11)
    print('Profil segmen pada skala asli:\n', susun_12.round(2).to_string())
    print('Jumlah anggota tiap segmen:', susun_01['segmen'].value_counts().sort_index().to_dict())
    print('Inertia model terpilih:', round(float(susun_08[susun_11].inertia_), 4))
    assert susun_01['segmen'].nunique() == susun_11
    assert np.isfinite(susun_12.to_numpy()).all()
    print('Pemetaan kelompok pelanggan telah dibuat.')

if __name__ == "__main__":
    susun_03()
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

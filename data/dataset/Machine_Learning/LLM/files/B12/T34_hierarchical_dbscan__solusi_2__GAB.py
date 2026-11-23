import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
# konfigurasi awal
from sklearn.cluster import AgglomerativeClustering, DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score
def info_inti():
    uji_utama, data_final = make_blobs(n_samples=510,  centers=4,  n_features=2,
                      cluster_std=0.74,  random_state=673)
    rekap_set = np.random.default_rng(673 + 5)
    hasil_baru = rekap_set.uniform(low=-8.5, high=8.5, size=(22,  2))
    uji_utama = np.vstack([uji_utama,  hasil_baru])
    data_final = np.r_[data_final, np.full(len(hasil_baru),  -1)]
    berkas_utama = StandardScaler().fit_transform(uji_utama)
    berkas_mhs = {
        'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
        'DBSCAN': DBSCAN(eps=0.56, min_samples=8)
    }
    uji_final = []
    jumlah_proses = {}
    for info_olah, bobot_akhir in berkas_mhs.items():
        kumpulan_set = bobot_akhir.fit_predict(berkas_utama)
        jumlah_proses[info_olah] = kumpulan_set
        kelas_akhir = set(kumpulan_set) - {-1}
        daftar_akhir = -1 != kumpulan_set
        kumpulan_final = silhouette_score(berkas_utama[daftar_akhir],  kumpulan_set[daftar_akhir]) if 1 < len(kelas_akhir) and len(kelas_akhir) < daftar_akhir.sum() else np.nan
        uji_final.append({'metode': info_olah, 'cluster': len(kelas_akhir),
                        'noise': int(np.sum(-1 == kumpulan_set)), 'silhouette': kumpulan_final,
                        'ARI': adjusted_rand_score(data_final, kumpulan_set)})
    skor_olah = pd.DataFrame(uji_final)
    print('Nilai Laporan:')
    print('Data Nilai:',  berkas_utama.shape)
    print('Keluaran Laporan:',  skor_olah.round(4).to_string(index=False))
    for info_olah, kumpulan_set in jumlah_proses.items():
        rekap_proses = pd.Series(kumpulan_set).value_counts().sort_index().to_dict()
        print('Keluaran Total:', info_olah, 'Nilai Informasi:',  rekap_proses)
        print('Keluaran Laporan:', kumpulan_set[:10].tolist())
    print('Output Data:')
    print('Cek Output:',  int(np.sum(jumlah_proses['DBSCAN'] != jumlah_proses['Agglomerative'])))
    assert all(len(berkas_utama) == len(kumpulan_set) for kumpulan_set in jumlah_proses.values())
    assert np.isfinite(berkas_utama).all()
    print('Total Nilai:')


# konfigurasi awal
if "__main__" == __name__:
    info_inti()
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
# Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
# DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
# Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.

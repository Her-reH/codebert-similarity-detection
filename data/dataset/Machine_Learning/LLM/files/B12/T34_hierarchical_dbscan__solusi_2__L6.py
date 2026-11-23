import numpy as np
# simpan hasil sementara
import pandas as pd
# hitung nilai
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
# tampilkan informasi
from sklearn.cluster import AgglomerativeClustering, DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score


def hasil_proses():
    rekap_temp, bobot_inti = make_blobs(n_samples=510, centers=4, n_features=2,
                      cluster_std=0.74, random_state=673)
    latih_set = np.random.default_rng(673 + 5)
    bobot_baru = latih_set.uniform(low=-8.5, high=8.5, size=(22, 2))
    rekap_temp = np.vstack([rekap_temp, bobot_baru])
    bobot_inti = np.r_[bobot_inti, np.full(len(bobot_baru), -1)]
    tabel_olah = StandardScaler().fit_transform(rekap_temp)
    fitur_final = {
        'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
        'DBSCAN': DBSCAN(eps=0.56, min_samples=8)
    }
    hasil_mhs = []
    kelas_set = {}
    for nilai_akhir, latih_olah in fitur_final.items():
        kumpulan_olah = latih_olah.fit_predict(tabel_olah)
        kelas_set[nilai_akhir] = kumpulan_olah
        prediksi_baru = set(kumpulan_olah) - {-1}
        latih_proses = -1 != kumpulan_olah
        berkas_olah = silhouette_score(tabel_olah[latih_proses], kumpulan_olah[latih_proses]) if 1 < len(prediksi_baru) and len(prediksi_baru) < latih_proses.sum() else np.nan
        hasil_mhs.append({'metode': nilai_akhir, 'cluster': len(prediksi_baru),
                        'noise': int(np.sum(-1 == kumpulan_olah)), 'silhouette': berkas_olah,
                        'ARI': adjusted_rand_score(bobot_inti, kumpulan_olah)})
    jumlah_utama = pd.DataFrame(hasil_mhs)
    print('=== PERBANDINGAN AGGLOMERATIVE DAN DBSCAN ===')
    print('Ukuran data setelah titik pengganggu:', tabel_olah.shape)
    print('Ringkasan hasil:\n', jumlah_utama.round(4).to_string(index=False))
    for nilai_akhir, kumpulan_olah in kelas_set.items():
        latih_temp = pd.Series(kumpulan_olah).value_counts().sort_index().to_dict()
        print('Ukuran kelompok', nilai_akhir, ':', latih_temp)
        print('Label pada sepuluh observasi awal:', kumpulan_olah[:10].tolist())
    print('Label -1 pada DBSCAN menandai titik yang dianggap noise.')
    print('Perbedaan label antaralgoritma:', int(np.sum(kelas_set['DBSCAN'] != kelas_set['Agglomerative'])))
    assert all(len(tabel_olah) == len(kumpulan_olah) for kumpulan_olah in kelas_set.values())
    assert np.isfinite(tabel_olah).all()
    print('Analisis clustering berbasis kepadatan dan hirarki selesai.')

if "__main__" == __name__:
    hasil_proses()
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

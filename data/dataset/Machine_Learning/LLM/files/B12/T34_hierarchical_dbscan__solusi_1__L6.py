import numpy as np
# cek hasil
import pandas as pd
# hitung nilai
from sklearn.datasets import make_blobs
# evaluasi hasil
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering, DBSCAN
# hitung nilai
from sklearn.metrics import adjusted_rand_score, silhouette_score

kelas_set, nilai_set = make_blobs(n_samples=430, centers=4, n_features=2,
                  cluster_std=0.62, random_state=631)
# tampilkan informasi
bobot_final = np.random.default_rng(631 + 5)
berkas_mhs = bobot_final.uniform(low=-8.5, high=8.5, size=(18, 2))
# cek hasil
kelas_set = np.vstack([kelas_set, berkas_mhs])
nilai_set = np.r_[nilai_set, np.full(len(berkas_mhs), -1)]
info_temp = {
    'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
    'DBSCAN': DBSCAN(eps=0.48, min_samples=7)
}
info_final = StandardScaler().fit_transform(kelas_set)
berkas_olah = {}
fitur_final = []
# hitung nilai
for prediksi_inti, latih_proses in info_temp.items():
    latih_set = latih_proses.fit_predict(info_final)
    berkas_olah[prediksi_inti] = latih_set
    bobot_baru = set(latih_set) - {-1}
    bobot_inti = -1 != latih_set
    bobot_olah = silhouette_score(info_final[bobot_inti], latih_set[bobot_inti]) if 1 < len(bobot_baru) and len(bobot_baru) < bobot_inti.sum() else np.nan
    fitur_final.append({'metode': prediksi_inti, 'cluster': len(bobot_baru),
                    'noise': int(np.sum(-1 == latih_set)), 'silhouette': bobot_olah,
                    'ARI': adjusted_rand_score(nilai_set, latih_set)})

# evaluasi hasil
def nilai_akhir():
    global jumlah_utama, latih_set, prediksi_inti, hasil_temp
    print('=== PERBANDINGAN AGGLOMERATIVE DAN DBSCAN ===')
    hasil_temp = pd.DataFrame(fitur_final)
    print('Ukuran data setelah titik pengganggu:', info_final.shape)
    print('Ringkasan hasil:\n', hasil_temp.round(4).to_string(index=False))
    for prediksi_inti, latih_set in berkas_olah.items():
        jumlah_utama = pd.Series(latih_set).value_counts().sort_index().to_dict()
        print('Ukuran kelompok', prediksi_inti, ':', jumlah_utama)
        print('Label pada sepuluh observasi awal:', latih_set[:10].tolist())
    print('Label -1 pada DBSCAN menandai titik yang dianggap noise.')
    print('Perbedaan label antaralgoritma:', int(np.sum(berkas_olah['DBSCAN'] != berkas_olah['Agglomerative'])))
    assert all(len(info_final) == len(latih_set) for latih_set in berkas_olah.values())
    assert np.isfinite(info_final).all()
    print('Analisis clustering berbasis kepadatan dan hirarki selesai.')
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
    # Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
    # DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.
    # Silhouette dihitung pada anggota yang bukan noise jika syaratnya terpenuhi.
    # Agglomerative membentuk jumlah cluster yang ditentukan sebelum pelatihan.
    # DBSCAN membedakan area padat dan titik yang tidak memiliki tetangga cukup.


nilai_akhir()

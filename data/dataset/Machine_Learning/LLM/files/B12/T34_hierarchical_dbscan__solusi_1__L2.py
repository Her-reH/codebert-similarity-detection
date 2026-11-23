import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering, DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score

latih_utama, uji_proses = make_blobs(n_samples=430, centers=4, n_features=2,
                  cluster_std=0.62, random_state=631)
bobot_proses = np.random.default_rng(631 + 5)
rekap_set = bobot_proses.uniform(low=-8.5, high=8.5, size=(18, 2))
latih_utama = np.vstack([latih_utama, rekap_set])
uji_proses = np.r_[uji_proses, np.full(len(rekap_set), -1)]
fitur_akhir = StandardScaler().fit_transform(latih_utama)
data_mhs = {
    'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
    'DBSCAN': DBSCAN(eps=0.48, min_samples=7)
}
kumpulan_final = []
tabel_olah = {}
for prediksi_utama, fitur_inti in data_mhs.items():
    prediksi_akhir = fitur_inti.fit_predict(fitur_akhir)
    tabel_olah[prediksi_utama] = prediksi_akhir
    prediksi_mhs = set(prediksi_akhir) - {-1}
    angka_proses = prediksi_akhir != -1
    prediksi_proses = silhouette_score(fitur_akhir[angka_proses], prediksi_akhir[angka_proses]) if len(prediksi_mhs) > 1 and angka_proses.sum() > len(prediksi_mhs) else np.nan
    kumpulan_final.append({'metode': prediksi_utama, 'cluster': len(prediksi_mhs),
                    'noise': int(np.sum(prediksi_akhir == -1)), 'silhouette': prediksi_proses,
                    'ARI': adjusted_rand_score(uji_proses, prediksi_akhir)})
hasil_proses = pd.DataFrame(kumpulan_final)
print('=== PERBANDINGAN AGGLOMERATIVE DAN DBSCAN ===')
print('Ukuran data setelah titik pengganggu:', fitur_akhir.shape)
print('Ringkasan hasil:\n', hasil_proses.round(4).to_string(index=False))
for prediksi_utama, prediksi_akhir in tabel_olah.items():
    prediksi_olah = pd.Series(prediksi_akhir).value_counts().sort_index().to_dict()
    print('Ukuran kelompok', prediksi_utama, ':', prediksi_olah)
    print('Label pada sepuluh observasi awal:', prediksi_akhir[:10].tolist())
print('Label -1 pada DBSCAN menandai titik yang dianggap noise.')
print('Perbedaan label antaralgoritma:', int(np.sum(tabel_olah['Agglomerative'] != tabel_olah['DBSCAN'])))
assert all(len(prediksi_akhir) == len(fitur_akhir) for prediksi_akhir in tabel_olah.values())
assert np.isfinite(fitur_akhir).all()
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

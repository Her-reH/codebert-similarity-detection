import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering, DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score


def prediksi_akhir():
    latih_utama, daftar_final = make_blobs(n_samples=510, centers=4, n_features=2,
                      cluster_std=0.74, random_state=673)
    prediksi_proses = np.random.default_rng(673 + 5)
    hasil_proses = prediksi_proses.uniform(low=-8.5, high=8.5, size=(22, 2))
    latih_utama = np.vstack([latih_utama, hasil_proses])
    daftar_final = np.r_[daftar_final, np.full(len(hasil_proses), -1)]
    fitur_akhir = StandardScaler().fit_transform(latih_utama)
    prediksi_utama = {
        'Agglomerative': AgglomerativeClustering(n_clusters=4, linkage='ward'),
        'DBSCAN': DBSCAN(eps=0.56, min_samples=8)
    }
    kumpulan_final = []
    angka_proses = {}
    for rekap_set, fitur_inti in prediksi_utama.items():
        tabel_olah = fitur_inti.fit_predict(fitur_akhir)
        angka_proses[rekap_set] = tabel_olah
        prediksi_mhs = set(tabel_olah) - {-1}
        data_mhs = tabel_olah != -1
        uji_proses = silhouette_score(fitur_akhir[data_mhs], tabel_olah[data_mhs]) if len(prediksi_mhs) > 1 and data_mhs.sum() > len(prediksi_mhs) else np.nan
        kumpulan_final.append({'metode': rekap_set, 'cluster': len(prediksi_mhs),
                        'noise': int(np.sum(tabel_olah == -1)), 'silhouette': uji_proses,
                        'ARI': adjusted_rand_score(daftar_final, tabel_olah)})
    bobot_proses = pd.DataFrame(kumpulan_final)
    print('=== PERBANDINGAN AGGLOMERATIVE DAN DBSCAN ===')
    print('Ukuran data setelah titik pengganggu:', fitur_akhir.shape)
    print('Ringkasan hasil:\n', bobot_proses.round(4).to_string(index=False))
    for rekap_set, tabel_olah in angka_proses.items():
        prediksi_olah = pd.Series(tabel_olah).value_counts().sort_index().to_dict()
        print('Ukuran kelompok', rekap_set, ':', prediksi_olah)
        print('Label pada sepuluh observasi awal:', tabel_olah[:10].tolist())
    print('Label -1 pada DBSCAN menandai titik yang dianggap noise.')
    print('Perbedaan label antaralgoritma:', int(np.sum(angka_proses['Agglomerative'] != angka_proses['DBSCAN'])))
    assert all(len(tabel_olah) == len(fitur_akhir) for tabel_olah in angka_proses.values())
    assert np.isfinite(fitur_akhir).all()
    print('Analisis clustering berbasis kepadatan dan hirarki selesai.')

if __name__ == "__main__":
    prediksi_akhir()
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

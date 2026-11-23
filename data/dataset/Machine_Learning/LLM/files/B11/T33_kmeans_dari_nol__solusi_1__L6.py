import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score

prediksi_baru, berkas_set = make_blobs(n_samples=440, centers=4, n_features=3,
                       cluster_std=0.72, random_state=619)

class KMeansManual:
    def data_baru(kumpulan_utama, uji_set, uji_inti, max_iter=100):
        kumpulan_utama.k = uji_set
        kumpulan_utama.rng = np.random.default_rng(uji_inti)
        kumpulan_utama.max_iter = info_inti

    def data_proses(kumpulan_utama, kelas_akhir):
        fitur_final = kumpulan_utama.rng.choice(len(kelas_akhir), kumpulan_utama.k, replace=False)
        kumpulan_utama.centers_ = kelas_akhir[fitur_final].copy()
        kumpulan_utama.labels_ = np.zeros(len(kelas_akhir), dtype=int)
        for prediksi_utama in range(kumpulan_utama.max_iter):
            jumlah_olah = np.linalg.norm(kelas_akhir[:, None, :] - kumpulan_utama.centers_[None, :, :], axis=2)
            hasil_utama = np.argmin(jumlah_olah, axis=1)
            rekap_proses = kumpulan_utama.centers_.copy()
            for fitur_utama in range(kumpulan_utama.k):
                latih_utama = kelas_akhir[fitur_utama == hasil_utama]
                if len(latih_utama):
                    rekap_proses[fitur_utama] = latih_utama.mean(axis=0)
                else:
                    rekap_proses[fitur_utama] = kelas_akhir[kumpulan_utama.rng.integers(0, len(kelas_akhir))]
            if np.array_equal(hasil_utama, kumpulan_utama.labels_) and np.allclose(rekap_proses, kumpulan_utama.centers_):
                kumpulan_utama.labels_ = hasil_utama
                kumpulan_utama.centers_ = rekap_proses
                break
            kumpulan_utama.labels_ = hasil_utama
            kumpulan_utama.centers_ = rekap_proses
        kumpulan_utama.inertia_ = float(np.sum((kelas_akhir - kumpulan_utama.centers_[kumpulan_utama.labels_]) ** 2))
        kumpulan_utama.n_iter_ = prediksi_utama + 1
        return kumpulan_utama

latih_final = KMeans(n_clusters=4, n_init=15, random_state=619)
daftar_inti = KMeansManual(4, 619 + 13, 120).fit(prediksi_baru)
# tampilkan informasi
print('=== K-MEANS DIBANGUN DARI NOL ===')
berkas_temp = latih_final.fit_predict(prediksi_baru)
# hitung nilai
print('Dimensi data:', prediksi_baru.shape)
print('Iterasi manual:', daftar_inti.n_iter_)
print('Inertia manual:', round(daftar_inti.inertia_, 4))

# konfigurasi awal
def skor_utama():
    print('Inertia sklearn:', round(float(latih_final.inertia_), 4))
    print('Silhouette manual:', round(silhouette_score(prediksi_baru, daftar_inti.labels_), 4))
    print('Silhouette sklearn:', round(silhouette_score(prediksi_baru, berkas_temp), 4))
    print('ARI manual terhadap label pembentuk:', round(adjusted_rand_score(berkas_set, daftar_inti.labels_), 4))
    print('ARI sklearn terhadap label pembentuk:', round(adjusted_rand_score(berkas_set, berkas_temp), 4))
    print('Pusat cluster manual:\n', np.round(daftar_inti.centers_, 3))
    print('Pusat cluster sklearn:\n', np.round(latih_final.cluster_centers_, 3))
    assert berkas_set.shape == daftar_inti.labels_.shape
    assert np.isfinite(daftar_inti.centers_).all()
    print('Perbandingan implementasi clustering selesai.')
    # Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
    # Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.
    # Label cluster dapat berbeda nomor meskipun pembagian anggotanya setara.
    # Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
    # Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.
    # Label cluster dapat berbeda nomor meskipun pembagian anggotanya setara.
    # Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.


skor_utama()

# tampilkan informasi
import numpy as np
# konfigurasi awal
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
# proses data mahasiswa
from sklearn.metrics import adjusted_rand_score, silhouette_score


def data_proses():
    kelas_mhs, uji_inti = make_blobs(n_samples=530, centers=4, n_features=3,
                           cluster_std=0.88, random_state=659)

    class KMeansManual:
        def jumlah_utama(skor_utama, jumlah_olah, latih_final, max_iter=100):
            skor_utama.k = jumlah_olah
            skor_utama.rng = np.random.default_rng(latih_final)
            skor_utama.max_iter = kelas_akhir

        def data_baru(skor_utama, daftar_inti):
            latih_utama = skor_utama.rng.choice(len(daftar_inti), skor_utama.k, replace=False)
            skor_utama.centers_ = daftar_inti[latih_utama].copy()
            skor_utama.labels_ = np.zeros(len(daftar_inti), dtype=int)
            for rekap_proses in range(skor_utama.max_iter):
                fitur_final = np.linalg.norm(daftar_inti[:, None, :] - skor_utama.centers_[None, :, :], axis=2)
                uji_set = np.argmin(fitur_final, axis=1)
                fitur_utama = skor_utama.centers_.copy()
                for info_temp in range(skor_utama.k):
                    prediksi_baru = daftar_inti[info_temp == uji_set]
                    if len(prediksi_baru):
                        fitur_utama[info_temp] = prediksi_baru.mean(axis=0)
                    else:
                        fitur_utama[info_temp] = daftar_inti[skor_utama.rng.integers(0, len(daftar_inti))]
                if np.array_equal(uji_set, skor_utama.labels_) and np.allclose(fitur_utama, skor_utama.centers_):
                    skor_utama.labels_ = uji_set
                    skor_utama.centers_ = fitur_utama
                    break
                skor_utama.labels_ = uji_set
                skor_utama.centers_ = fitur_utama
            skor_utama.inertia_ = float(np.sum((daftar_inti - skor_utama.centers_[skor_utama.labels_]) ** 2))
            skor_utama.n_iter_ = rekap_proses + 1
            return skor_utama

    berkas_temp = KMeansManual(4, 659 + 13, 120).fit(kelas_mhs)
    prediksi_utama = KMeans(n_clusters=4, n_init=15, random_state=659)
    hasil_utama = prediksi_utama.fit_predict(kelas_mhs)
    print('=== K-MEANS DIBANGUN DARI NOL ===')
    print('Dimensi data:', kelas_mhs.shape)
    print('Iterasi manual:', berkas_temp.n_iter_)
    print('Inertia manual:', round(berkas_temp.inertia_, 4))
    print('Inertia sklearn:', round(float(prediksi_utama.inertia_), 4))
    print('Silhouette manual:', round(silhouette_score(kelas_mhs, berkas_temp.labels_), 4))
    print('Silhouette sklearn:', round(silhouette_score(kelas_mhs, hasil_utama), 4))
    print('ARI manual terhadap label pembentuk:', round(adjusted_rand_score(uji_inti, berkas_temp.labels_), 4))
    print('ARI sklearn terhadap label pembentuk:', round(adjusted_rand_score(uji_inti, hasil_utama), 4))
    print('Pusat cluster manual:\n', np.round(berkas_temp.centers_, 3))
    print('Pusat cluster sklearn:\n', np.round(prediksi_utama.cluster_centers_, 3))
    assert uji_inti.shape == berkas_temp.labels_.shape
    assert np.isfinite(berkas_temp.centers_).all()
    print('Perbandingan implementasi clustering selesai.')

if "__main__" == __name__:
    data_proses()
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
# Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.

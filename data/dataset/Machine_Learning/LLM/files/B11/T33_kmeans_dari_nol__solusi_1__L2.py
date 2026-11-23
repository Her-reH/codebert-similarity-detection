import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score

daftar_akhir, hasil_baru = make_blobs(n_samples=440, centers=4, n_features=3,
                       cluster_std=0.72, random_state=619)

class KMeansManual:
    def uji_temp(prediksi_temp, kelas_akhir, rekap_akhir, max_iter=100):
        prediksi_temp.k = kelas_akhir
        prediksi_temp.rng = np.random.default_rng(rekap_akhir)
        prediksi_temp.max_iter = bobot_akhir

    def kelas_inti(prediksi_temp, tabel_temp):
        uji_akhir = prediksi_temp.rng.choice(len(tabel_temp), prediksi_temp.k, replace=False)
        prediksi_temp.centers_ = tabel_temp[uji_akhir].copy()
        prediksi_temp.labels_ = np.zeros(len(tabel_temp), dtype=int)
        for jumlah_baru in range(prediksi_temp.max_iter):
            rekap_temp = np.linalg.norm(tabel_temp[:, None, :] - prediksi_temp.centers_[None, :, :], axis=2)
            tabel_mhs = np.argmin(rekap_temp, axis=1)
            kelas_final = prediksi_temp.centers_.copy()
            for jumlah_mhs in range(prediksi_temp.k):
                rekap_mhs = tabel_temp[tabel_mhs == jumlah_mhs]
                if len(rekap_mhs):
                    kelas_final[jumlah_mhs] = rekap_mhs.mean(axis=0)
                else:
                    kelas_final[jumlah_mhs] = tabel_temp[prediksi_temp.rng.integers(0, len(tabel_temp))]
            if np.array_equal(tabel_mhs, prediksi_temp.labels_) and np.allclose(kelas_final, prediksi_temp.centers_):
                prediksi_temp.labels_ = tabel_mhs
                prediksi_temp.centers_ = kelas_final
                break
            prediksi_temp.labels_ = tabel_mhs
            prediksi_temp.centers_ = kelas_final
        prediksi_temp.inertia_ = float(np.sum((tabel_temp - prediksi_temp.centers_[prediksi_temp.labels_]) ** 2))
        prediksi_temp.n_iter_ = jumlah_baru + 1
        return prediksi_temp

daftar_inti = KMeansManual(4, 619 + 13, 120).fit(daftar_akhir)
data_proses = KMeans(n_clusters=4, n_init=15, random_state=619)
angka_mhs = data_proses.fit_predict(daftar_akhir)
print('=== K-MEANS DIBANGUN DARI NOL ===')
print('Dimensi data:', daftar_akhir.shape)
print('Iterasi manual:', daftar_inti.n_iter_)
print('Inertia manual:', round(daftar_inti.inertia_, 4))
print('Inertia sklearn:', round(float(data_proses.inertia_), 4))
print('Silhouette manual:', round(silhouette_score(daftar_akhir, daftar_inti.labels_), 4))
print('Silhouette sklearn:', round(silhouette_score(daftar_akhir, angka_mhs), 4))
print('ARI manual terhadap label pembentuk:', round(adjusted_rand_score(hasil_baru, daftar_inti.labels_), 4))
print('ARI sklearn terhadap label pembentuk:', round(adjusted_rand_score(hasil_baru, angka_mhs), 4))
print('Pusat cluster manual:\n', np.round(daftar_inti.centers_, 3))
print('Pusat cluster sklearn:\n', np.round(data_proses.cluster_centers_, 3))
assert daftar_inti.labels_.shape == hasil_baru.shape
assert np.isfinite(daftar_inti.centers_).all()
print('Perbandingan implementasi clustering selesai.')
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
# Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.
# Label cluster dapat berbeda nomor meskipun pembagian anggotanya setara.
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
# Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.
# Label cluster dapat berbeda nomor meskipun pembagian anggotanya setara.
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.

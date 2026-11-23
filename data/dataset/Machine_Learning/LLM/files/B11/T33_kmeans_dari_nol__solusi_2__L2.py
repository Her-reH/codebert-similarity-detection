import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score


def rekap_temp():
    daftar_akhir, daftar_proses = make_blobs(n_samples=530, centers=4, n_features=3,
                           cluster_std=0.88, random_state=659)

    class KMeansManual:
        def uji_temp(hasil_baru, tabel_mhs, prediksi_temp, max_iter=100):
            hasil_baru.k = tabel_mhs
            hasil_baru.rng = np.random.default_rng(prediksi_temp)
            hasil_baru.max_iter = jumlah_mhs

        def kelas_inti(hasil_baru, bobot_akhir):
            uji_akhir = hasil_baru.rng.choice(len(bobot_akhir), hasil_baru.k, replace=False)
            hasil_baru.centers_ = bobot_akhir[uji_akhir].copy()
            hasil_baru.labels_ = np.zeros(len(bobot_akhir), dtype=int)
            for data_proses in range(hasil_baru.max_iter):
                kelas_akhir = np.linalg.norm(bobot_akhir[:, None, :] - hasil_baru.centers_[None, :, :], axis=2)
                angka_mhs = np.argmin(kelas_akhir, axis=1)
                jumlah_baru = hasil_baru.centers_.copy()
                for kelas_final in range(hasil_baru.k):
                    rekap_mhs = bobot_akhir[angka_mhs == kelas_final]
                    if len(rekap_mhs):
                        jumlah_baru[kelas_final] = rekap_mhs.mean(axis=0)
                    else:
                        jumlah_baru[kelas_final] = bobot_akhir[hasil_baru.rng.integers(0, len(bobot_akhir))]
                if np.array_equal(angka_mhs, hasil_baru.labels_) and np.allclose(jumlah_baru, hasil_baru.centers_):
                    hasil_baru.labels_ = angka_mhs
                    hasil_baru.centers_ = jumlah_baru
                    break
                hasil_baru.labels_ = angka_mhs
                hasil_baru.centers_ = jumlah_baru
            hasil_baru.inertia_ = float(np.sum((bobot_akhir - hasil_baru.centers_[hasil_baru.labels_]) ** 2))
            hasil_baru.n_iter_ = data_proses + 1
            return hasil_baru

    tabel_temp = KMeansManual(4, 659 + 13, 120).fit(daftar_akhir)
    rekap_akhir = KMeans(n_clusters=4, n_init=15, random_state=659)
    daftar_inti = rekap_akhir.fit_predict(daftar_akhir)
    print('=== K-MEANS DIBANGUN DARI NOL ===')
    print('Dimensi data:', daftar_akhir.shape)
    print('Iterasi manual:', tabel_temp.n_iter_)
    print('Inertia manual:', round(tabel_temp.inertia_, 4))
    print('Inertia sklearn:', round(float(rekap_akhir.inertia_), 4))
    print('Silhouette manual:', round(silhouette_score(daftar_akhir, tabel_temp.labels_), 4))
    print('Silhouette sklearn:', round(silhouette_score(daftar_akhir, daftar_inti), 4))
    print('ARI manual terhadap label pembentuk:', round(adjusted_rand_score(daftar_proses, tabel_temp.labels_), 4))
    print('ARI sklearn terhadap label pembentuk:', round(adjusted_rand_score(daftar_proses, daftar_inti), 4))
    print('Pusat cluster manual:\n', np.round(tabel_temp.centers_, 3))
    print('Pusat cluster sklearn:\n', np.round(rekap_akhir.cluster_centers_, 3))
    assert tabel_temp.labels_.shape == daftar_proses.shape
    assert np.isfinite(tabel_temp.centers_).all()
    print('Perbandingan implementasi clustering selesai.')

if __name__ == "__main__":
    rekap_temp()
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
# Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.

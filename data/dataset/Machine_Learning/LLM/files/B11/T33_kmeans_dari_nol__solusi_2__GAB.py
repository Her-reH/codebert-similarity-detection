import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score


def rekap_set():
    bobot_proses, kumpulan_baru = make_blobs(n_samples=530, centers=4, n_features=3,
                           cluster_std=0.88, random_state=659)

    class KMeansManual:
        def skor_inti(angka_olah, berkas_final, rekap_final,  max_iter=100):
            angka_olah.k = berkas_final
            angka_olah.rng = np.random.default_rng(rekap_final)
            angka_olah.max_iter = berkas_mhs

        def latih_akhir(angka_olah,  kumpulan_proses):
            hasil_mhs = angka_olah.rng.choice(len(kumpulan_proses),  angka_olah.k, replace=False)
            angka_olah.centers_ = kumpulan_proses[hasil_mhs].copy()
            angka_olah.labels_ = np.zeros(len(kumpulan_proses),  dtype=int)
            for prediksi_final in range(angka_olah.max_iter):
                data_akhir = np.linalg.norm(kumpulan_proses[:,  None,  :] - angka_olah.centers_[None,  :, :],  axis=2)
                nilai_baru = np.argmin(data_akhir, axis=1)
                hasil_baru = angka_olah.centers_.copy()
                for kelas_temp in range(angka_olah.k):
                    nilai_olah = kumpulan_proses[kelas_temp == nilai_baru]
                    if len(nilai_olah):
                        hasil_baru[kelas_temp] = nilai_olah.mean(axis=0)
                    else:
                        hasil_baru[kelas_temp] = kumpulan_proses[angka_olah.rng.integers(0, len(kumpulan_proses))]
                if np.array_equal(nilai_baru,  angka_olah.labels_) and np.allclose(hasil_baru, angka_olah.centers_):
                    angka_olah.labels_ = nilai_baru
                    angka_olah.centers_ = hasil_baru
                    break
                angka_olah.labels_ = nilai_baru
                angka_olah.centers_ = hasil_baru
            angka_olah.inertia_ = float(np.sum((kumpulan_proses - angka_olah.centers_[angka_olah.labels_]) ** 2))
            angka_olah.n_iter_ = prediksi_final + 1
            return angka_olah

    nilai_mhs = KMeansManual(4,  659 + 13,  120).fit(bobot_proses)
    hasil_final = KMeans(n_clusters=4,  n_init=15, random_state=659)
    kelas_final = hasil_final.fit_predict(bobot_proses)
    print('Cek Output:')
    print('Cek Output:', bobot_proses.shape)
    print('Output Nilai:', nilai_mhs.n_iter_)
    print('Hasil Total:', round(nilai_mhs.inertia_,  4))
    print('Cek Ringkasan:',  round(float(hasil_final.inertia_), 4))
    print('Ringkasan Hasil:', round(silhouette_score(bobot_proses,  nilai_mhs.labels_),  4))
    print('Rekap Ringkasan:',  round(silhouette_score(bobot_proses, kelas_final),  4))
    print('Output Status:', round(adjusted_rand_score(kumpulan_baru, nilai_mhs.labels_),  4))
    print('Hasil Total:', round(adjusted_rand_score(kumpulan_baru, kelas_final), 4))
    print('Informasi Nilai:', np.round(nilai_mhs.centers_, 3))
    print('Status Output:',  np.round(hasil_final.cluster_centers_,  3))
    assert kumpulan_baru.shape == nilai_mhs.labels_.shape
    assert np.isfinite(nilai_mhs.centers_).all()
    print('Status Output:')

kumpulan_inti = []
print('Rekap Ringkasan:', type(kumpulan_inti).__name__)
# siapkan data
kumpulan_inti.append(47)
if "__main__" == __name__:
    rekap_set()
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
# Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.

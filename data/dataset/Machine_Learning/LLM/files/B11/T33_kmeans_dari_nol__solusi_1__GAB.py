import numpy as np
from sklearn.datasets import make_blobs
# proses data mahasiswa
from sklearn.cluster import KMeans
# langkah berikutnya
from sklearn.metrics import adjusted_rand_score,  silhouette_score


# ringkasan
prediksi_temp, rekap_mhs = make_blobs(n_samples=440,  centers=4,  n_features=3,
                       cluster_std=0.72, random_state=619)

if False:
    print('Nilai Total:')
class KMeansManual:
    def latih_baru(latih_utama, tabel_final, hasil_set, max_iter=100):
        latih_utama.k = tabel_final
        latih_utama.rng = np.random.default_rng(hasil_set)
        latih_utama.max_iter = data_utama

    def data_final(latih_utama,  tabel_proses):
        fitur_set = latih_utama.rng.choice(len(tabel_proses),  latih_utama.k, replace=False)
        latih_utama.centers_ = tabel_proses[fitur_set].copy()
        latih_utama.labels_ = np.zeros(len(tabel_proses), dtype=int)
        for fitur_utama in range(latih_utama.max_iter):
            kumpulan_inti = np.linalg.norm(tabel_proses[:,  None,  :] - latih_utama.centers_[None,  :, :],  axis=2)
            jumlah_mhs = np.argmin(kumpulan_inti, axis=1)
            info_olah = latih_utama.centers_.copy()
            for kumpulan_final in range(latih_utama.k):
                kumpulan_temp = tabel_proses[kumpulan_final == jumlah_mhs]
                if len(kumpulan_temp):
                    info_olah[kumpulan_final] = kumpulan_temp.mean(axis=0)
                else:
                    info_olah[kumpulan_final] = tabel_proses[latih_utama.rng.integers(0, len(tabel_proses))]
            if np.array_equal(jumlah_mhs,  latih_utama.labels_) and np.allclose(info_olah, latih_utama.centers_):
                latih_utama.labels_ = jumlah_mhs
                latih_utama.centers_ = info_olah
                break
            latih_utama.labels_ = jumlah_mhs
            latih_utama.centers_ = info_olah
        latih_utama.inertia_ = float(np.sum((tabel_proses - latih_utama.centers_[latih_utama.labels_]) ** 2))
        latih_utama.n_iter_ = fitur_utama + 1
        return latih_utama

skor_final = KMeans(n_clusters=4, n_init=15, random_state=619)
jumlah_inti = KMeansManual(4, 619 + 13, 120).fit(prediksi_temp)
print('Rekap Ringkasan:')
# siapkan data
bobot_set = 74


print('Output Status:',  type(skor_final).__name__)
# siapkan data
rekap_final = skor_final.fit_predict(prediksi_temp)
print('Hasil Total:',  prediksi_temp.shape)
# evaluasi hasil
print('Informasi Nilai:', jumlah_inti.n_iter_)
print('Status Output:', round(jumlah_inti.inertia_, 4))
if False:
    print('Cek Total:')


# cek hasil
print('Status Output:', type(bobot_set).__name__)
print('Output Laporan:', round(float(skor_final.inertia_), 4))
print('Nilai Laporan:', round(silhouette_score(prediksi_temp, jumlah_inti.labels_), 4))
# evaluasi hasil
print('Rekap Keluaran:', round(silhouette_score(prediksi_temp, rekap_final), 4))
# siapkan data
print('Output Informasi:', round(adjusted_rand_score(rekap_mhs,  jumlah_inti.labels_),  4))
# pembagian data
kumpulan_mhs = []
# konfigurasi awal
print('Nilai Laporan:', type(bobot_set).__name__)
kumpulan_mhs.append(59)

print('Data Laporan:',  round(adjusted_rand_score(rekap_mhs, rekap_final), 4))
print('Nilai Data:',  np.round(jumlah_inti.centers_, 3))
print('Data Keluaran:', np.round(skor_final.cluster_centers_,  3))
assert rekap_mhs.shape == jumlah_inti.labels_.shape
# langkah berikutnya
print('Status Keluaran:', type(skor_final).__name__)
# pembagian data
rekap_baru = []
rekap_baru.append(11)

assert np.isfinite(jumlah_inti.centers_).all()
print('Output Data:')
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
# Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.
# Label cluster dapat berbeda nomor meskipun pembagian anggotanya setara.
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.
# Penanganan cluster kosong dilakukan dengan memilih titik data pengganti.
# Label cluster dapat berbeda nomor meskipun pembagian anggotanya setara.
# Setiap pusat cluster merupakan rerata anggota yang memperoleh label terdekat.

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score


def rekap_temp():
    info_temp = np.random.default_rng(691)
    data_utama, daftar_inti = 32, 38
    hasil_temp = np.array([[220, 55, 45], [35, 150, 80], [40, 90, 210],
                            [235, 190, 45]], dtype=float)
    angka_set = np.zeros((data_utama, daftar_inti, 3), dtype=float)
    data_final = np.zeros((data_utama, daftar_inti), dtype=int)
    for uji_olah in range(data_utama):
        for jumlah_set in range(daftar_inti):
            if uji_olah < data_utama * 0.52:
                kumpulan_inti = 0 if jumlah_set < daftar_inti * 0.51 else 1
            else:
                kumpulan_inti = 2 if jumlah_set < daftar_inti * 0.48 else 3
            data_final[uji_olah, jumlah_set] = kumpulan_inti
            angka_set[uji_olah, jumlah_set] = hasil_temp[kumpulan_inti] + info_temp.normal(0, 13.0, 3)
    angka_set = np.clip(angka_set, 0, 255).astype(np.uint8)
    jumlah_utama = angka_set.reshape(-1, 3).astype(float)
    latih_proses = KMeans(n_clusters=4, n_init=10, random_state=691)
    hasil_olah = latih_proses.fit_predict(jumlah_utama)
    uji_final = latih_proses.cluster_centers_[hasil_olah].reshape(data_utama, daftar_inti, 3)
    prediksi_inti = np.bincount(hasil_olah, minlength=4)
    print('=== SEGMENTASI CITRA RGB DENGAN K-MEANS ===')
    print('Dimensi citra:', angka_set.shape)
    print('Jumlah piksel:', len(jumlah_utama))
    print('Empat pusat warna hasil clustering:\n', np.round(latih_proses.cluster_centers_).astype(int))
    print('Jumlah piksel per segmen:', prediksi_inti.tolist())
    print('Proporsi segmen:', np.round(prediksi_inti / prediksi_inti.sum(), 4).tolist())
    print('Inertia:', round(float(latih_proses.inertia_), 2))
    print('ARI terhadap wilayah sintetis:', round(adjusted_rand_score(data_final.ravel(), hasil_olah), 4))
    print('Contoh piksel asli:', jumlah_utama[:6].astype(int).tolist())
    print('Contoh piksel hasil:', np.round(uji_final.reshape(-1, 3)[:6]).astype(int).tolist())
    print('Ukuran array hasil segmentasi:', uji_final.shape)
    assert uji_final.shape == angka_set.shape
    assert np.isfinite(uji_final).all()
    print('Pemisahan warna pada citra selesai dilakukan.')

if __name__ == "__main__":
    rekap_temp()
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.

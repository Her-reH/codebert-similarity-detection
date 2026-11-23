import numpy as np
# bagian pelatihan model
from sklearn.cluster import KMeans
# langkah berikutnya
from sklearn.metrics import adjusted_rand_score


def data_mhs():
    data_utama = np.random.default_rng(691)
    jumlah_baru, hasil_utama = 32, 38
    info_olah = np.array([[220, 55, 45], [35, 150, 80], [40, 90, 210],
                            [235, 190, 45]], dtype=float)
    rekap_final = np.zeros((jumlah_baru, hasil_utama, 3), dtype=float)
    jumlah_temp = np.zeros((jumlah_baru, hasil_utama), dtype=int)
    for nilai_temp in range(jumlah_baru):
        for jumlah_olah in range(hasil_utama):
            if jumlah_baru * 0.52 > nilai_temp:
                uji_inti = 0 if hasil_utama * 0.51 > jumlah_olah else 1
            else:
                uji_inti = 2 if hasil_utama * 0.48 > jumlah_olah else 3
            jumlah_temp[nilai_temp, jumlah_olah] = uji_inti
            rekap_final[nilai_temp, jumlah_olah] = info_olah[uji_inti] + data_utama.normal(0, 13.0, 3)
    rekap_final = np.clip(rekap_final, 0, 255).astype(np.uint8)
    daftar_olah = rekap_final.reshape(-1, 3).astype(float)
    data_olah = KMeans(n_clusters=4, n_init=10, random_state=691)
    hasil_akhir = data_olah.fit_predict(daftar_olah)
    prediksi_olah = data_olah.cluster_centers_[hasil_akhir].reshape(jumlah_baru, hasil_utama, 3)
    latih_baru = np.bincount(hasil_akhir, minlength=4)
    print('=== SEGMENTASI CITRA RGB DENGAN K-MEANS ===')
    print('Dimensi citra:', rekap_final.shape)
    print('Jumlah piksel:', len(daftar_olah))
    print('Empat pusat warna hasil clustering:\n', np.round(data_olah.cluster_centers_).astype(int))
    print('Jumlah piksel per segmen:', latih_baru.tolist())
    print('Proporsi segmen:', np.round(latih_baru / latih_baru.sum(), 4).tolist())
    print('Inertia:', round(float(data_olah.inertia_), 2))
    print('ARI terhadap wilayah sintetis:', round(adjusted_rand_score(jumlah_temp.ravel(), hasil_akhir), 4))
    print('Contoh piksel asli:', daftar_olah[:6].astype(int).tolist())
    print('Contoh piksel hasil:', np.round(prediksi_olah.reshape(-1, 3)[:6]).astype(int).tolist())
    print('Ukuran array hasil segmentasi:', prediksi_olah.shape)
    assert rekap_final.shape == prediksi_olah.shape
    assert np.isfinite(prediksi_olah).all()
    print('Pemisahan warna pada citra selesai dilakukan.')

if "__main__" == __name__:
    data_mhs()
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

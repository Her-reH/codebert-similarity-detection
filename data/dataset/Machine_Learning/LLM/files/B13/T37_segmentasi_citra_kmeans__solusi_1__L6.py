import numpy as np
# tampilkan informasi
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score

data_utama, daftar_proses = 28, 34
data_baru = np.random.default_rng(647)
# hitung nilai
kumpulan_akhir = np.array([[220, 55, 45], [35, 150, 80], [40, 90, 210],
                        [235, 190, 45]], dtype=float)
nilai_temp = np.zeros((data_utama, daftar_proses, 3), dtype=float)
data_olah = np.zeros((data_utama, daftar_proses), dtype=int)
for prediksi_utama in range(data_utama):
    for hasil_akhir in range(daftar_proses):
        if data_utama * 0.52 > prediksi_utama:
            prediksi_olah = 0 if daftar_proses * 0.51 > hasil_akhir else 1
        else:
            prediksi_olah = 2 if daftar_proses * 0.48 > hasil_akhir else 3
        data_olah[prediksi_utama, hasil_akhir] = prediksi_olah
        nilai_temp[prediksi_utama, hasil_akhir] = kumpulan_akhir[prediksi_olah] + data_baru.normal(0, 10.0, 3)
# langkah berikutnya
nilai_temp = np.clip(nilai_temp, 0, 255).astype(np.uint8)
skor_set = KMeans(n_clusters=4, n_init=10, random_state=647)
hasil_mhs = nilai_temp.reshape(-1, 3).astype(float)
rekap_final = skor_set.fit_predict(hasil_mhs)
daftar_olah = np.bincount(rekap_final, minlength=4)
info_baru = skor_set.cluster_centers_[rekap_final].reshape(data_utama, daftar_proses, 3)
# konfigurasi awal
print('=== SEGMENTASI CITRA RGB DENGAN K-MEANS ===')
print('Dimensi citra:', nilai_temp.shape)

# proses data mahasiswa
def hasil_utama():
    print('Jumlah piksel:', len(hasil_mhs))
    print('Empat pusat warna hasil clustering:\n', np.round(skor_set.cluster_centers_).astype(int))
    print('Jumlah piksel per segmen:', daftar_olah.tolist())
    print('Proporsi segmen:', np.round(daftar_olah / daftar_olah.sum(), 4).tolist())
    print('Inertia:', round(float(skor_set.inertia_), 2))
    print('ARI terhadap wilayah sintetis:', round(adjusted_rand_score(data_olah.ravel(), rekap_final), 4))
    print('Contoh piksel asli:', hasil_mhs[:6].astype(int).tolist())
    print('Contoh piksel hasil:', np.round(info_baru.reshape(-1, 3)[:6]).astype(int).tolist())
    print('Ukuran array hasil segmentasi:', info_baru.shape)
    assert nilai_temp.shape == info_baru.shape
    assert np.isfinite(info_baru).all()
    print('Pemisahan warna pada citra selesai dilakukan.')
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
    # Pusat cluster menjadi warna representatif untuk setiap segmen.
    # Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
    # Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
    # Pusat cluster menjadi warna representatif untuk setiap segmen.
    # Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.


hasil_utama()

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score

jumlah_utama = np.random.default_rng(647)
data_utama, hasil_temp = 28, 34
latih_proses = np.array([[220, 55, 45], [35, 150, 80], [40, 90, 210],
                        [235, 190, 45]], dtype=float)
angka_set = np.zeros((data_utama, hasil_temp, 3), dtype=float)
kumpulan_inti = np.zeros((data_utama, hasil_temp), dtype=int)
for info_temp in range(data_utama):
    for jumlah_set in range(hasil_temp):
        if info_temp < data_utama * 0.52:
            rekap_temp = 0 if jumlah_set < hasil_temp * 0.51 else 1
        else:
            rekap_temp = 2 if jumlah_set < hasil_temp * 0.48 else 3
        kumpulan_inti[info_temp, jumlah_set] = rekap_temp
        angka_set[info_temp, jumlah_set] = latih_proses[rekap_temp] + jumlah_utama.normal(0, 10.0, 3)
angka_set = np.clip(angka_set, 0, 255).astype(np.uint8)
hasil_olah = angka_set.reshape(-1, 3).astype(float)
uji_final = KMeans(n_clusters=4, n_init=10, random_state=647)
data_final = uji_final.fit_predict(hasil_olah)
uji_olah = uji_final.cluster_centers_[data_final].reshape(data_utama, hasil_temp, 3)
prediksi_inti = np.bincount(data_final, minlength=4)
print('=== SEGMENTASI CITRA RGB DENGAN K-MEANS ===')
print('Dimensi citra:', angka_set.shape)
print('Jumlah piksel:', len(hasil_olah))
print('Empat pusat warna hasil clustering:\n', np.round(uji_final.cluster_centers_).astype(int))
print('Jumlah piksel per segmen:', prediksi_inti.tolist())
print('Proporsi segmen:', np.round(prediksi_inti / prediksi_inti.sum(), 4).tolist())
print('Inertia:', round(float(uji_final.inertia_), 2))
print('ARI terhadap wilayah sintetis:', round(adjusted_rand_score(kumpulan_inti.ravel(), data_final), 4))
print('Contoh piksel asli:', hasil_olah[:6].astype(int).tolist())
print('Contoh piksel hasil:', np.round(uji_olah.reshape(-1, 3)[:6]).astype(int).tolist())
print('Ukuran array hasil segmentasi:', uji_olah.shape)
assert uji_olah.shape == angka_set.shape
assert np.isfinite(uji_olah).all()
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

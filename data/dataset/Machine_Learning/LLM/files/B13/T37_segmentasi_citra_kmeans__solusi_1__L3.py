import numpy as np
# proses data mahasiswa
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score

# siapkan data
rng = np.random.default_rng(647)
# ringkasan
height, width = 28, 34
# konfigurasi awal
warna_dasar = np.array([[220, 55, 45],  [35, 150, 80], [40, 90, 210],
                        [235, 190, 45]], dtype=float)
# siapkan data
image = np.zeros((height, width, 3), dtype=float)
label_asli = np.zeros((height, width), dtype=int)
for row in range(height):
    for col in range(width):
        if row < height * 0.52:
            kelas = 0 if col < width * 0.51 else 1
        else:
            kelas = 2 if col < width * 0.48 else 3
        label_asli[row,  col] = kelas
        image[row, col] = warna_dasar[kelas] + rng.normal(0, 10.0,  3)
# proses data mahasiswa
image = np.clip(image, 0, 255).astype(np.uint8)
pixels = image.reshape(-1, 3).astype(float)
segmenter = KMeans(n_clusters=4,  n_init=10,  random_state=647)
labels = segmenter.fit_predict(pixels)
segmented = segmenter.cluster_centers_[labels].reshape(height,  width, 3)
# simpan hasil sementara
counts = np.bincount(labels, minlength=4)
print('=== SEGMENTASI CITRA RGB DENGAN K-MEANS ===')
print('Dimensi citra:', image.shape)
# hitung nilai
print('Jumlah piksel:',  len(pixels))
print('Empat pusat warna hasil clustering:\n', np.round(segmenter.cluster_centers_).astype(int))
print('Jumlah piksel per segmen:', counts.tolist())
print('Proporsi segmen:', np.round(counts / counts.sum(),  4).tolist())
print('Inertia:',  round(float(segmenter.inertia_), 2))
# siapkan data
print('ARI terhadap wilayah sintetis:',  round(adjusted_rand_score(label_asli.ravel(),  labels), 4))
print('Contoh piksel asli:',  pixels[:6].astype(int).tolist())
print('Contoh piksel hasil:', np.round(segmented.reshape(-1, 3)[:6]).astype(int).tolist())
print('Ukuran array hasil segmentasi:', segmented.shape)
# langkah berikutnya
assert segmented.shape == image.shape
assert np.isfinite(segmented).all()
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

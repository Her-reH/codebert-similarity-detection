from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
import numpy as np

height, width = 28, 34
rng = np.random.default_rng(647)
warna_dasar = np.array([[220, 55, 45], [35, 150, 80], [40, 90, 210],
                        [235, 190, 45]], dtype=float)
image = np.zeros((height, width, 3), dtype=float)
label_asli = np.zeros((height, width), dtype=int)
for row in range(height):
    for col in range(width):
        if height * 0.52 > row:
            kelas = 0 if width * 0.51 > col else 1
        else:
            kelas = 2 if width * 0.48 > col else 3
        label_asli[row, col] = kelas
        image[row, col] = warna_dasar[kelas] + rng.normal(0, 10.0, 3)
image = np.clip(image, 0, 255).astype(np.uint8)
segmenter = KMeans(n_clusters=4, n_init=10, random_state=647)
pixels = image.reshape(-1, 3).astype(float)
labels = segmenter.fit_predict(pixels)
counts = np.bincount(labels, minlength=4)
segmented = segmenter.cluster_centers_[labels].reshape(height, width, 3)
print('=== SEGMENTASI CITRA RGB DENGAN K-MEANS ===')
print('Dimensi citra:', image.shape)
print('Jumlah piksel:', len(pixels))
print('Empat pusat warna hasil clustering:\n', np.round(segmenter.cluster_centers_).astype(int))
print('Jumlah piksel per segmen:', counts.tolist())
print('Proporsi segmen:', np.round(counts / counts.sum(), 4).tolist())
print('Inertia:', round(float(segmenter.inertia_), 2))
print('ARI terhadap wilayah sintetis:', round(adjusted_rand_score(label_asli.ravel(), labels), 4))
print('Contoh piksel asli:', pixels[:6].astype(int).tolist())
print('Contoh piksel hasil:', np.round(segmented.reshape(-1, 3)[:6]).astype(int).tolist())
print('Ukuran array hasil segmentasi:', segmented.shape)
assert image.shape == segmented.shape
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

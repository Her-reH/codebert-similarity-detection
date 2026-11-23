import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score


def susun_05():
    susun_10 = np.random.default_rng(691)
    susun_03, susun_15 = 32, 38
    susun_14 = np.array([[220, 55, 45], [35, 150, 80], [40, 90, 210],
                            [235, 190, 45]], dtype=float)
    susun_04 = np.zeros((susun_03, susun_15, 3), dtype=float)
    susun_07 = np.zeros((susun_03, susun_15), dtype=int)
    for susun_11 in range(susun_03):
        for susun_01 in range(susun_15):
            if susun_11 < susun_03 * 0.52:
                susun_06 = 0 if susun_01 < susun_15 * 0.51 else 1
            else:
                susun_06 = 2 if susun_01 < susun_15 * 0.48 else 3
            susun_07[susun_11, susun_01] = susun_06
            susun_04[susun_11, susun_01] = susun_14[susun_06] + susun_10.normal(0, 13.0, 3)
    susun_04 = np.clip(susun_04, 0, 255).astype(np.uint8)
    susun_09 = susun_04.reshape(-1, 3).astype(float)
    susun_13 = KMeans(n_clusters=4, n_init=10, random_state=691)
    susun_08 = susun_13.fit_predict(susun_09)
    susun_12 = susun_13.cluster_centers_[susun_08].reshape(susun_03, susun_15, 3)
    susun_02 = np.bincount(susun_08, minlength=4)
    print('=== PEMETAAN WARNA PIKSEL MENJADI SEGMEN ===')
    print('Dimensi citra:', susun_04.shape)
    print('Jumlah piksel:', len(susun_09))
    print('Empat pusat warna hasil clustering:\n', np.round(susun_13.cluster_centers_).astype(int))
    print('Jumlah piksel per segmen:', susun_02.tolist())
    print('Proporsi segmen:', np.round(susun_02 / susun_02.sum(), 4).tolist())
    print('Inertia:', round(float(susun_13.inertia_), 2))
    print('ARI terhadap wilayah sintetis:', round(adjusted_rand_score(susun_07.ravel(), susun_08), 4))
    print('Contoh piksel asli:', susun_09[:6].astype(int).tolist())
    print('Contoh piksel hasil:', np.round(susun_12.reshape(-1, 3)[:6]).astype(int).tolist())
    print('Ukuran array hasil segmentasi:', susun_12.shape)
    assert susun_12.shape == susun_04.shape
    assert np.isfinite(susun_12).all()
    print('Pemisahan warna pada citra selesai dilakukan.')

if __name__ == "__main__":
    susun_05()
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

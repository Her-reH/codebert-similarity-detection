import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

susun_17 = np.random.default_rng(659)
susun_15 = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
            'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
            'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
susun_13 = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
            'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
            'pengalaman belanja sangat buruk', 'fitur tidak berfungsi dengan baik']
susun_11 = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
susun_06, susun_19 = [], []
for susun_09, susun_03 in [(1, susun_15), (0, susun_13)]:
    for susun_08 in range(64):
        susun_18 = susun_03[int(susun_17.integers(0, len(susun_03)))]
        if susun_17.random() < 0.68:
            susun_18 = str(susun_17.choice(susun_11)) + ' ' + susun_18
        if susun_17.random() < 0.18:
            susun_18 += ' ' + str(susun_17.choice(['sekali', 'kemarin', 'terima kasih']))
        susun_06.append(susun_18)
        susun_19.append(susun_09)
susun_02, susun_01, susun_25, susun_24 = train_test_split(
    susun_06, susun_19, test_size=0.24, random_state=659, stratify=susun_19)
susun_23 = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
susun_21 = susun_23.fit_transform(susun_02)
susun_20 = susun_23.transform(susun_01)
susun_10 = {
    'MultinomialNB': MultinomialNB(alpha=0.75),
    'LogisticRegression': LogisticRegression(C=1.1, max_iter=1000),
    'LinearSVC': LinearSVC(C=0.9)
}
susun_14 = {}
for susun_12, susun_04 in susun_10.items():
    susun_04.fit(susun_21, susun_25)
    susun_07 = susun_04.predict(susun_20)
    susun_14[susun_12] = susun_07
    print(susun_12, 'akurasi:', round(accuracy_score(susun_24, susun_07), 4))
print('=== KLASIFIKASI POLARITAS TEKS ULASAN ===')
print('Jumlah ulasan:', len(susun_06), '| fitur TF-IDF:', susun_21.shape[1])
print('Proporsi sentimen positif:', round(float(np.mean(susun_19)), 3))
for susun_12, susun_07 in susun_14.items():
    print('\\nModel:', susun_12)
    print('Confusion matrix:\\n', confusion_matrix(susun_24, susun_07))
    print(classification_report(susun_24, susun_07, target_names=['negatif', 'positif'], zero_division=0))
susun_05 = ['pelayanan cepat dan sangat ramah', 'barang rusak serta mengecewakan']
for susun_18, susun_16 in zip(susun_05, susun_10['LogisticRegression'].predict(susun_23.transform(susun_05))):
    print('Contoh:', susun_18, '=>', 'positif' if susun_16 == 1 else 'negatif')
assert all(len(susun_22) == len(susun_24) for susun_22 in susun_14.values())
assert np.isfinite(susun_21.data).all()
print('Perbandingan model sentimen selesai.')
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

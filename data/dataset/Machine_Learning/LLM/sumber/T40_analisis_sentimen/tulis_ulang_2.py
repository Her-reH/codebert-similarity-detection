import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def susun_09():
    susun_18 = np.random.default_rng(709)
    susun_16 = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
                'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
                'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
    susun_14 = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
                'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
                'pengalaman belanja sangat buruk', 'fitur tidak berfungsi dengan baik']
    susun_12 = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
    susun_06, susun_20 = [], []
    for susun_10, susun_03 in [(1, susun_16), (0, susun_14)]:
        for susun_08 in range(72):
            susun_19 = susun_03[int(susun_18.integers(0, len(susun_03)))]
            if susun_18.random() < 0.68:
                susun_19 = str(susun_18.choice(susun_12)) + ' ' + susun_19
            if susun_18.random() < 0.18:
                susun_19 += ' ' + str(susun_18.choice(['sekali', 'kemarin', 'terima kasih']))
            susun_06.append(susun_19)
            susun_20.append(susun_10)
    susun_02, susun_01, susun_26, susun_25 = train_test_split(
        susun_06, susun_20, test_size=0.22, random_state=709, stratify=susun_20)
    susun_24 = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
    susun_22 = susun_24.fit_transform(susun_02)
    susun_21 = susun_24.transform(susun_01)
    susun_11 = {
        'MultinomialNB': MultinomialNB(alpha=0.95),
        'LogisticRegression': LogisticRegression(C=1.35, max_iter=1000),
        'LinearSVC': LinearSVC(C=1.2)
    }
    susun_15 = {}
    for susun_13, susun_04 in susun_11.items():
        susun_04.fit(susun_22, susun_26)
        susun_07 = susun_04.predict(susun_21)
        susun_15[susun_13] = susun_07
        print(susun_13, 'akurasi:', round(accuracy_score(susun_25, susun_07), 4))
    print('=== KLASIFIKASI POLARITAS TEKS ULASAN ===')
    print('Jumlah ulasan:', len(susun_06), '| fitur TF-IDF:', susun_22.shape[1])
    print('Proporsi sentimen positif:', round(float(np.mean(susun_20)), 3))
    for susun_13, susun_07 in susun_15.items():
        print('\\nModel:', susun_13)
        print('Confusion matrix:\\n', confusion_matrix(susun_25, susun_07))
        print(classification_report(susun_25, susun_07, target_names=['negatif', 'positif'], zero_division=0))
    susun_05 = ['pelayanan cepat dan sangat ramah', 'barang rusak serta mengecewakan']
    for susun_19, susun_17 in zip(susun_05, susun_11['LogisticRegression'].predict(susun_24.transform(susun_05))):
        print('Contoh:', susun_19, '=>', 'positif' if susun_17 == 1 else 'negatif')
    assert all(len(susun_23) == len(susun_25) for susun_23 in susun_15.values())
    assert np.isfinite(susun_22.data).all()
    print('Perbandingan model sentimen selesai.')

if __name__ == "__main__":
    susun_09()
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

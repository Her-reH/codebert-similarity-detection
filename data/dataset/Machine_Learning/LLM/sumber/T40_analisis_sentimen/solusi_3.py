import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


class EksperimenKampus:
    def jalankan(self):
        rng = np.random.default_rng(751)
        positive = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
                    'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
                    'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
        negative = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
                    'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
                    'pengalaman belanja sangat buruk', 'fitur tidak berfungsi dengan baik']
        modifiers = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
        corpus, target = [], []
        for label, bank in [(1, positive), (0, negative)]:
            for idx in range(56):
                sentence = bank[int(rng.integers(0, len(bank)))]
                if rng.random() < 0.68:
                    sentence = str(rng.choice(modifiers)) + ' ' + sentence
                if rng.random() < 0.18:
                    sentence += ' ' + str(rng.choice(['sekali', 'kemarin', 'terima kasih']))
                corpus.append(sentence)
                target.append(label)
        X_train, X_test, y_train, y_test = train_test_split(
            corpus, target, test_size=0.27, random_state=751, stratify=target)
        vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
        train_matrix = vectorizer.fit_transform(X_train)
        test_matrix = vectorizer.transform(X_test)
        models = {
            'MultinomialNB': MultinomialNB(alpha=0.6),
            'LogisticRegression': LogisticRegression(C=0.85, max_iter=1000),
            'LinearSVC': LinearSVC(C=0.75)
        }
        outputs = {}
        for name, classifier in models.items():
            classifier.fit(train_matrix, y_train)
            guess = classifier.predict(test_matrix)
            outputs[name] = guess
            print(name, 'akurasi:', round(accuracy_score(y_test, guess), 4))
        print('=== ANALISIS SENTIMEN ULASAN SINTETIS ===')
        print('Jumlah ulasan:', len(corpus), '| fitur TF-IDF:', train_matrix.shape[1])
        print('Proporsi sentimen positif:', round(float(np.mean(target)), 3))
        for name, guess in outputs.items():
            print('\\nModel:', name)
            print('Confusion matrix:\\n', confusion_matrix(y_test, guess))
            print(classification_report(y_test, guess, target_names=['negatif', 'positif'], zero_division=0))
        contoh = ['pelayanan cepat dan sangat ramah', 'barang rusak serta mengecewakan']
        for sentence, result in zip(contoh, models['LogisticRegression'].predict(vectorizer.transform(contoh))):
            print('Contoh:', sentence, '=>', 'positif' if result == 1 else 'negatif')
        assert all(len(value) == len(y_test) for value in outputs.values())
        assert np.isfinite(train_matrix.data).all()
        print('Perbandingan model sentimen selesai.')

if __name__ == "__main__":
    EksperimenKampus().jalankan()
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.

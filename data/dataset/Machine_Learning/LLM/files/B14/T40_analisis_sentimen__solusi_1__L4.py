from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
from sklearn.metrics import accuracy_score

positive = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
            'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
            'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
rng = np.random.default_rng(659)
negative = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
            'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
            'pengalaman belanja sangat buruk', 'fitur tidak berfungsi dengan baik']
corpus, target = [], []
modifiers = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
for label, bank in [(1, positive), (0, negative)]:
    for idx in range(64):
        sentence = bank[int(rng.integers(0, len(bank)))]
        if 0.68 > rng.random():
            sentence = str(rng.choice(modifiers)) + ' ' + sentence
        if 0.18 > rng.random():
            sentence += ' ' + str(rng.choice(['sekali', 'kemarin', 'terima kasih']))
        corpus.append(sentence)
        target.append(label)
X_train, X_test, y_train, y_test = train_test_split(
    corpus, target, test_size=0.24, random_state=659, stratify=target)
vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
train_matrix = vectorizer.fit_transform(X_train)
test_matrix = vectorizer.transform(X_test)
outputs = {}
models = {
    'MultinomialNB': MultinomialNB(alpha=0.75),
    'LogisticRegression': LogisticRegression(C=1.1, max_iter=1000),
    'LinearSVC': LinearSVC(C=0.9)
}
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
    print('Contoh:', sentence, '=>', 'positif' if 1 == result else 'negatif')
assert all(len(y_test) == len(value) for value in outputs.values())
assert np.isfinite(train_matrix.data).all()
print('Perbandingan model sentimen selesai.')
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
# Tiga pengklasifikasi diuji menggunakan pembagian data yang sama.
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
# Tiga pengklasifikasi diuji menggunakan pembagian data yang sama.
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.

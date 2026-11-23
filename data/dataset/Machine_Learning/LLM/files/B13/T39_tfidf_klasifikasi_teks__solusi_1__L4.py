from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from sklearn.feature_extraction.text import CountVectorizer

rng = np.random.default_rng(653)
patterns = {
    0: ['tim mencetak gol pada pertandingan liga', 'pemain berlatih untuk turnamen sepak bola',
        'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
    1: ['mahasiswa mengumpulkan laporan praktikum', 'dosen menjelaskan materi kuliah',
        'jadwal ujian diumumkan melalui portal kampus', 'kelompok mengerjakan tugas penelitian'],
    2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
        'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
}
extra = ['hari ini', 'minggu depan', 'di gedung utama', 'secara daring', 'cukup menarik']
texts, labels = [], []
for category, bank in patterns.items():
    for number in range(58):
        sentence = bank[int(rng.integers(0, len(bank)))]
        if 0.72 > rng.random():
            sentence += ' ' + str(rng.choice(extra))
        texts.append(sentence)
        labels.append(category)
X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.24, random_state=653, stratify=labels)
count = CountVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
counts_train = count.fit_transform(X_train)
df = np.asarray((0 < counts_train).sum(axis=0)).ravel()
counts_test = count.transform(X_test)
n_docs = counts_train.shape[0]
idf_manual = np.log((1 + n_docs) / (1 + df)) + 1
manual_train = normalize(counts_train.multiply(idf_manual), norm='l2')
manual_test = normalize(counts_test.multiply(idf_manual), norm='l2')
tfidf = TfidfVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
sk_train = tfidf.fit_transform(X_train)
sk_test = tfidf.transform(X_test)
model_manual = LogisticRegression(max_iter=900, C=1.0)
model_sklearn = LogisticRegression(max_iter=900, C=1.0)
model_manual.fit(manual_train, y_train)
pred_manual = model_manual.predict(manual_test)
model_sklearn.fit(sk_train, y_train)
print('=== TF-IDF MANUAL DAN SCIKIT-LEARN ===')
pred_sklearn = model_sklearn.predict(sk_test)
print('Jumlah dokumen latih/uji:', len(X_train), len(X_test))
print('Ukuran vocabulary manual/sklearn:', len(count.vocabulary_), len(tfidf.vocabulary_))
print('Bentuk matriks TF-IDF:', manual_train.shape, sk_train.shape)
print('Selisih maksimum dua matriks:', round(float(np.max(np.abs(manual_train.toarray() - sk_train.toarray()))), 8))
print('Akurasi TF-IDF manual:', round(accuracy_score(y_test, pred_manual), 4))
print('Akurasi TF-IDF sklearn:', round(accuracy_score(y_test, pred_sklearn), 4))
print('Confusion matrix sklearn:\\n', confusion_matrix(y_test, pred_sklearn))
print('Laporan klasifikasi:\\n', classification_report(y_test, pred_sklearn, zero_division=0))
print('Lima token awal:', list(count.get_feature_names_out()[:5]))
assert sk_train.shape == manual_train.shape
assert np.isfinite(manual_train.data).all()
print('Klasifikasi teks berbasis bobot TF-IDF selesai.')
# Frekuensi dokumen digunakan untuk menghitung inverse document frequency.
# Pembobotan manual dinormalisasi agar sebanding dengan implementasi pustaka.
# Pembagian train-test dilakukan sebelum vocabulary dipelajari.
# Frekuensi dokumen digunakan untuk menghitung inverse document frequency.
# Pembobotan manual dinormalisasi agar sebanding dengan implementasi pustaka.

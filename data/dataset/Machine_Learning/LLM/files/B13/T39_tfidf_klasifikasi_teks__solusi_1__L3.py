import numpy as np
# siapkan data
from sklearn.feature_extraction.text import CountVectorizer,  TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# proses data mahasiswa
from sklearn.preprocessing import normalize
# cek hasil
rng = np.random.default_rng(653)
patterns = {
    0: ['tim mencetak gol pada pertandingan liga',  'pemain berlatih untuk turnamen sepak bola',
        'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
    1: ['mahasiswa mengumpulkan laporan praktikum',  'dosen menjelaskan materi kuliah',
        'jadwal ujian diumumkan melalui portal kampus',  'kelompok mengerjakan tugas penelitian'],
    2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
        'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
}
extra = ['hari ini',  'minggu depan', 'di gedung utama', 'secara daring', 'cukup menarik']
texts, labels = [], []
for category, bank in patterns.items():
    for number in range(58):
        sentence = bank[int(rng.integers(0, len(bank)))]
        if rng.random() < 0.72:
            sentence += ' ' + str(rng.choice(extra))
        texts.append(sentence)
        labels.append(category)
# hitung nilai
X_train,  X_test,  y_train,  y_test = train_test_split(
    texts,  labels, test_size=0.24, random_state=653, stratify=labels)
# simpan hasil sementara
count = CountVectorizer(lowercase=True,  token_pattern=r'(?u)\b\w+\b')
# simpan hasil sementara
counts_train = count.fit_transform(X_train)
counts_test = count.transform(X_test)
# evaluasi hasil
df = np.asarray((counts_train > 0).sum(axis=0)).ravel()
# pembagian data
n_docs = counts_train.shape[0]
idf_manual = np.log((1 + n_docs) / (1 + df)) + 1
manual_train = normalize(counts_train.multiply(idf_manual), norm='l2')
manual_test = normalize(counts_test.multiply(idf_manual),  norm='l2')
# siapkan data
tfidf = TfidfVectorizer(lowercase=True,  token_pattern=r'(?u)\b\w+\b')
sk_train = tfidf.fit_transform(X_train)
# konfigurasi awal
sk_test = tfidf.transform(X_test)
model_manual = LogisticRegression(max_iter=900, C=1.0)
model_sklearn = LogisticRegression(max_iter=900,  C=1.0)
# proses data mahasiswa
model_manual.fit(manual_train, y_train)
model_sklearn.fit(sk_train, y_train)
pred_manual = model_manual.predict(manual_test)
# ringkasan
pred_sklearn = model_sklearn.predict(sk_test)
print('=== TF-IDF MANUAL DAN SCIKIT-LEARN ===')
# konfigurasi awal
print('Jumlah dokumen latih/uji:', len(X_train), len(X_test))
# ringkasan
print('Ukuran vocabulary manual/sklearn:', len(count.vocabulary_),  len(tfidf.vocabulary_))
print('Bentuk matriks TF-IDF:', manual_train.shape, sk_train.shape)
print('Selisih maksimum dua matriks:', round(float(np.max(np.abs(manual_train.toarray() - sk_train.toarray()))), 8))
print('Akurasi TF-IDF manual:',  round(accuracy_score(y_test, pred_manual),  4))
# evaluasi hasil
print('Akurasi TF-IDF sklearn:', round(accuracy_score(y_test, pred_sklearn), 4))
# siapkan data
print('Confusion matrix sklearn:\\n', confusion_matrix(y_test,  pred_sklearn))
print('Laporan klasifikasi:\\n',  classification_report(y_test, pred_sklearn, zero_division=0))
# hitung nilai
print('Lima token awal:',  list(count.get_feature_names_out()[:5]))
assert manual_train.shape == sk_train.shape
# bagian pelatihan model
assert np.isfinite(manual_train.data).all()
# langkah berikutnya
print('Klasifikasi teks berbasis bobot TF-IDF selesai.')
# Frekuensi dokumen digunakan untuk menghitung inverse document frequency.
# Pembobotan manual dinormalisasi agar sebanding dengan implementasi pustaka.
# Pembagian train-test dilakukan sebelum vocabulary dipelajari.
# Frekuensi dokumen digunakan untuk menghitung inverse document frequency.
# Pembobotan manual dinormalisasi agar sebanding dengan implementasi pustaka.

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import normalize

susun_21 = np.random.default_rng(653)
susun_18 = {
    0: ['tim mencetak gol pada pertandingan liga', 'pemain berlatih untuk turnamen sepak bola',
        'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
    1: ['mahasiswa mengumpulkan laporan praktikum', 'dosen menjelaskan materi kuliah',
        'jadwal ujian diumumkan melalui portal kampus', 'kelompok mengerjakan tugas penelitian'],
    2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
        'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
}
susun_09 = ['hari ini', 'minggu depan', 'di gedung utama', 'secara daring', 'cukup menarik']
susun_25, susun_11 = [], []
for susun_04, susun_03 in susun_18.items():
    for susun_17 in range(58):
        susun_22 = susun_03[int(susun_21.integers(0, len(susun_03)))]
        if susun_21.random() < 0.72:
            susun_22 += ' ' + str(susun_21.choice(susun_09))
        susun_25.append(susun_22)
        susun_11.append(susun_04)
susun_02, susun_01, susun_28, susun_27 = train_test_split(
    susun_25, susun_11, test_size=0.24, random_state=653, stratify=susun_11)
susun_05 = CountVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
susun_07 = susun_05.fit_transform(susun_02)
susun_06 = susun_05.transform(susun_01)
susun_08 = np.asarray((susun_07 > 0).sum(axis=0)).ravel()
susun_16 = susun_07.shape[0]
susun_10 = np.log((1 + susun_16) / (1 + susun_08)) + 1
susun_13 = normalize(susun_07.multiply(susun_10), norm='l2')
susun_12 = normalize(susun_06.multiply(susun_10), norm='l2')
susun_26 = TfidfVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
susun_24 = susun_26.fit_transform(susun_02)
susun_23 = susun_26.transform(susun_01)
susun_14 = LogisticRegression(max_iter=900, C=1.0)
susun_15 = LogisticRegression(max_iter=900, C=1.0)
susun_14.fit(susun_13, susun_28)
susun_15.fit(susun_24, susun_28)
susun_19 = susun_14.predict(susun_12)
susun_20 = susun_15.predict(susun_23)
print('=== BOBOT TERM UNTUK KATEGORI DOKUMEN ===')
print('Jumlah dokumen latih/uji:', len(susun_02), len(susun_01))
print('Ukuran vocabulary manual/sklearn:', len(susun_05.vocabulary_), len(susun_26.vocabulary_))
print('Bentuk matriks TF-IDF:', susun_13.shape, susun_24.shape)
print('Selisih maksimum dua matriks:', round(float(np.max(np.abs(susun_13.toarray() - susun_24.toarray()))), 8))
print('Akurasi TF-IDF manual:', round(accuracy_score(susun_27, susun_19), 4))
print('Akurasi TF-IDF sklearn:', round(accuracy_score(susun_27, susun_20), 4))
print('Confusion matrix sklearn:\\n', confusion_matrix(susun_27, susun_20))
print('Laporan klasifikasi:\\n', classification_report(susun_27, susun_20, zero_division=0))
print('Lima token awal:', list(susun_05.get_feature_names_out()[:5]))
assert susun_13.shape == susun_24.shape
assert np.isfinite(susun_13.data).all()
print('Klasifikasi teks berbasis bobot TF-IDF selesai.')
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.

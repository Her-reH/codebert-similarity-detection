import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import normalize


def susun_11():
    susun_22 = np.random.default_rng(701)
    susun_19 = {
        0: ['tim mencetak gol pada pertandingan liga', 'pemain berlatih untuk turnamen sepak bola',
            'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
        1: ['mahasiswa mengumpulkan laporan praktikum', 'dosen menjelaskan materi kuliah',
            'jadwal ujian diumumkan melalui portal kampus', 'kelompok mengerjakan tugas penelitian'],
        2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
            'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
    }
    susun_09 = ['hari ini', 'minggu depan', 'di gedung utama', 'secara daring', 'cukup menarik']
    susun_26, susun_12 = [], []
    for susun_04, susun_03 in susun_19.items():
        for susun_18 in range(67):
            susun_23 = susun_03[int(susun_22.integers(0, len(susun_03)))]
            if susun_22.random() < 0.72:
                susun_23 += ' ' + str(susun_22.choice(susun_09))
            susun_26.append(susun_23)
            susun_12.append(susun_04)
    susun_02, susun_01, susun_29, susun_28 = train_test_split(
        susun_26, susun_12, test_size=0.22, random_state=701, stratify=susun_12)
    susun_05 = CountVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
    susun_07 = susun_05.fit_transform(susun_02)
    susun_06 = susun_05.transform(susun_01)
    susun_08 = np.asarray((susun_07 > 0).sum(axis=0)).ravel()
    susun_17 = susun_07.shape[0]
    susun_10 = np.log((1 + susun_17) / (1 + susun_08)) + 1
    susun_14 = normalize(susun_07.multiply(susun_10), norm='l2')
    susun_13 = normalize(susun_06.multiply(susun_10), norm='l2')
    susun_27 = TfidfVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
    susun_25 = susun_27.fit_transform(susun_02)
    susun_24 = susun_27.transform(susun_01)
    susun_15 = LogisticRegression(max_iter=900, C=1.4)
    susun_16 = LogisticRegression(max_iter=900, C=1.4)
    susun_15.fit(susun_14, susun_29)
    susun_16.fit(susun_25, susun_29)
    susun_20 = susun_15.predict(susun_13)
    susun_21 = susun_16.predict(susun_24)
    print('=== BOBOT TERM UNTUK KATEGORI DOKUMEN ===')
    print('Jumlah dokumen latih/uji:', len(susun_02), len(susun_01))
    print('Ukuran vocabulary manual/sklearn:', len(susun_05.vocabulary_), len(susun_27.vocabulary_))
    print('Bentuk matriks TF-IDF:', susun_14.shape, susun_25.shape)
    print('Selisih maksimum dua matriks:', round(float(np.max(np.abs(susun_14.toarray() - susun_25.toarray()))), 8))
    print('Akurasi TF-IDF manual:', round(accuracy_score(susun_28, susun_20), 4))
    print('Akurasi TF-IDF sklearn:', round(accuracy_score(susun_28, susun_21), 4))
    print('Confusion matrix sklearn:\\n', confusion_matrix(susun_28, susun_21))
    print('Laporan klasifikasi:\\n', classification_report(susun_28, susun_21, zero_division=0))
    print('Lima token awal:', list(susun_05.get_feature_names_out()[:5]))
    assert susun_14.shape == susun_25.shape
    assert np.isfinite(susun_14.data).all()
    print('Klasifikasi teks berbasis bobot TF-IDF selesai.')

if __name__ == "__main__":
    susun_11()

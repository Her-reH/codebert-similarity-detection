import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def bobot_utama():
    info_inti = np.random.default_rng(709)
    fitur_proses = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
                'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
                'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
    kumpulan_set = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
                'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
                'pengalaman belanja sangat buruk', 'fitur tidak berfungsi dengan baik']
    tabel_temp = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
    jumlah_final, fitur_final = [], []
    for daftar_akhir, jumlah_temp in [(1, fitur_proses), (0, kumpulan_set)]:
        for daftar_utama in range(72):
            angka_olah = jumlah_temp[int(info_inti.integers(0, len(jumlah_temp)))]
            if info_inti.random() < 0.68:
                angka_olah = str(info_inti.choice(tabel_temp)) + ' ' + angka_olah
            if info_inti.random() < 0.18:
                angka_olah += ' ' + str(info_inti.choice(['sekali', 'kemarin', 'terima kasih']))
            jumlah_final.append(angka_olah)
            fitur_final.append(daftar_akhir)
    data_inti, tabel_akhir, rekap_baru, info_mhs = train_test_split(
        jumlah_final, fitur_final, test_size=0.22, random_state=709, stratify=fitur_final)
    berkas_set = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
    uji_utama = berkas_set.fit_transform(data_inti)
    nilai_temp = berkas_set.transform(tabel_akhir)
    jumlah_akhir = {
        'MultinomialNB': MultinomialNB(alpha=0.95),
        'LogisticRegression': LogisticRegression(C=1.35, max_iter=1000),
        'LinearSVC': LinearSVC(C=1.2)
    }
    bobot_inti = {}
    for uji_temp, tabel_utama in jumlah_akhir.items():
        tabel_utama.fit(uji_utama, rekap_baru)
        kelas_set = tabel_utama.predict(nilai_temp)
        bobot_inti[uji_temp] = kelas_set
        print(uji_temp, 'akurasi:', round(accuracy_score(info_mhs, kelas_set), 4))
    print('=== ANALISIS SENTIMEN ULASAN SINTETIS ===')
    print('Jumlah ulasan:', len(jumlah_final), '| fitur TF-IDF:', uji_utama.shape[1])
    print('Proporsi sentimen positif:', round(float(np.mean(fitur_final)), 3))
    for uji_temp, kelas_set in bobot_inti.items():
        print('\\nModel:', uji_temp)
        print('Confusion matrix:\\n', confusion_matrix(info_mhs, kelas_set))
        print(classification_report(info_mhs, kelas_set, target_names=['negatif', 'positif'], zero_division=0))
    data_temp = ['pelayanan cepat dan sangat ramah', 'barang rusak serta mengecewakan']
    for angka_olah, daftar_temp in zip(data_temp, jumlah_akhir['LogisticRegression'].predict(berkas_set.transform(data_temp))):
        print('Contoh:', angka_olah, '=>', 'positif' if daftar_temp == 1 else 'negatif')
    assert all(len(latih_utama) == len(info_mhs) for latih_utama in bobot_inti.values())
    assert np.isfinite(uji_utama.data).all()
    print('Perbandingan model sentimen selesai.')

if __name__ == "__main__":
    bobot_utama()
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.

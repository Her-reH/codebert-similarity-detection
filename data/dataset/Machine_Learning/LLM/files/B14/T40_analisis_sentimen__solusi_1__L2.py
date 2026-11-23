import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

daftar_temp = np.random.default_rng(659)
bobot_inti = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
            'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
            'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
uji_temp = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
            'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
            'pengalaman belanja sangat buruk', 'fitur tidak berfungsi dengan baik']
jumlah_akhir = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
jumlah_final, angka_olah = [], []
for bobot_utama, jumlah_temp in [(1, bobot_inti), (0, uji_temp)]:
    for daftar_utama in range(64):
        info_inti = jumlah_temp[int(daftar_temp.integers(0, len(jumlah_temp)))]
        if daftar_temp.random() < 0.68:
            info_inti = str(daftar_temp.choice(jumlah_akhir)) + ' ' + info_inti
        if daftar_temp.random() < 0.18:
            info_inti += ' ' + str(daftar_temp.choice(['sekali', 'kemarin', 'terima kasih']))
        jumlah_final.append(info_inti)
        angka_olah.append(bobot_utama)
data_inti, tabel_akhir, info_mhs, berkas_set = train_test_split(
    jumlah_final, angka_olah, test_size=0.24, random_state=659, stratify=angka_olah)
latih_utama = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
nilai_temp = latih_utama.fit_transform(data_inti)
fitur_final = latih_utama.transform(tabel_akhir)
daftar_akhir = {
    'MultinomialNB': MultinomialNB(alpha=0.75),
    'LogisticRegression': LogisticRegression(C=1.1, max_iter=1000),
    'LinearSVC': LinearSVC(C=0.9)
}
kumpulan_set = {}
for tabel_temp, tabel_utama in daftar_akhir.items():
    tabel_utama.fit(nilai_temp, info_mhs)
    kelas_set = tabel_utama.predict(fitur_final)
    kumpulan_set[tabel_temp] = kelas_set
    print(tabel_temp, 'akurasi:', round(accuracy_score(berkas_set, kelas_set), 4))
print('=== ANALISIS SENTIMEN ULASAN SINTETIS ===')
print('Jumlah ulasan:', len(jumlah_final), '| fitur TF-IDF:', nilai_temp.shape[1])
print('Proporsi sentimen positif:', round(float(np.mean(angka_olah)), 3))
for tabel_temp, kelas_set in kumpulan_set.items():
    print('\\nModel:', tabel_temp)
    print('Confusion matrix:\\n', confusion_matrix(berkas_set, kelas_set))
    print(classification_report(berkas_set, kelas_set, target_names=['negatif', 'positif'], zero_division=0))
data_temp = ['pelayanan cepat dan sangat ramah', 'barang rusak serta mengecewakan']
for info_inti, fitur_proses in zip(data_temp, daftar_akhir['LogisticRegression'].predict(latih_utama.transform(data_temp))):
    print('Contoh:', info_inti, '=>', 'positif' if fitur_proses == 1 else 'negatif')
assert all(len(uji_utama) == len(berkas_set) for uji_utama in kumpulan_set.values())
assert np.isfinite(nilai_temp.data).all()
print('Perbandingan model sentimen selesai.')
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
# Tiga pengklasifikasi diuji menggunakan pembagian data yang sama.
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
# Tiga pengklasifikasi diuji menggunakan pembagian data yang sama.
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.

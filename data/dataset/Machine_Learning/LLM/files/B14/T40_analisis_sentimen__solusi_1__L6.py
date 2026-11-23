import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

hasil_mhs = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
            'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
            'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
angka_set = np.random.default_rng(659)
latih_akhir = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
            'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
            'pengalaman belanja sangat buruk', 'fitur tidak berfungsi dengan baik']
# bagian pelatihan model
berkas_proses, info_proses = [], []
tabel_proses = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
# proses data mahasiswa
for info_utama, tabel_mhs in [(1, hasil_mhs), (0, latih_akhir)]:
    for rekap_olah in range(64):
        kumpulan_set = tabel_mhs[int(angka_set.integers(0, len(tabel_mhs)))]
        if 0.68 > angka_set.random():
            kumpulan_set = str(angka_set.choice(tabel_proses)) + ' ' + kumpulan_set
        if 0.18 > angka_set.random():
            kumpulan_set += ' ' + str(angka_set.choice(['sekali', 'kemarin', 'terima kasih']))
        berkas_proses.append(kumpulan_set)
        info_proses.append(info_utama)
daftar_final, latih_baru, rekap_temp, fitur_olah = train_test_split(
    berkas_proses, info_proses, test_size=0.24, random_state=659, stratify=info_proses)
# konfigurasi awal
kelas_mhs = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
# evaluasi hasil
fitur_akhir = kelas_mhs.fit_transform(daftar_final)
fitur_final = kelas_mhs.transform(latih_baru)

def skor_inti():
    global info_final, jumlah_temp, kelas_olah, bobot_baru, kelas_temp, latih_set, angka_temp, kumpulan_set, kumpulan_inti
    latih_set = {}
    bobot_baru = {
        'MultinomialNB': MultinomialNB(alpha=0.75),
        'LogisticRegression': LogisticRegression(C=1.1, max_iter=1000),
        'LinearSVC': LinearSVC(C=0.9)
    }
    for kelas_temp, info_final in bobot_baru.items():
        info_final.fit(fitur_akhir, rekap_temp)
        kelas_olah = info_final.predict(fitur_final)
        latih_set[kelas_temp] = kelas_olah
        print(kelas_temp, 'akurasi:', round(accuracy_score(fitur_olah, kelas_olah), 4))
    print('=== ANALISIS SENTIMEN ULASAN SINTETIS ===')
    print('Jumlah ulasan:', len(berkas_proses), '| fitur TF-IDF:', fitur_akhir.shape[1])
    print('Proporsi sentimen positif:', round(float(np.mean(info_proses)), 3))
    for kelas_temp, kelas_olah in latih_set.items():
        print('\\nModel:', kelas_temp)
        print('Confusion matrix:\\n', confusion_matrix(fitur_olah, kelas_olah))
        print(classification_report(fitur_olah, kelas_olah, target_names=['negatif', 'positif'], zero_division=0))
    jumlah_temp = ['pelayanan cepat dan sangat ramah', 'barang rusak serta mengecewakan']
    for kumpulan_set, angka_temp in zip(jumlah_temp, bobot_baru['LogisticRegression'].predict(kelas_mhs.transform(jumlah_temp))):
        print('Contoh:', kumpulan_set, '=>', 'positif' if 1 == angka_temp else 'negatif')
    assert all(len(fitur_olah) == len(kumpulan_inti) for kumpulan_inti in latih_set.values())
    assert np.isfinite(fitur_akhir.data).all()
    print('Perbandingan model sentimen selesai.')
    # Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
    # TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
    # Tiga pengklasifikasi diuji menggunakan pembagian data yang sama.
    # Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
    # TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
    # Tiga pengklasifikasi diuji menggunakan pembagian data yang sama.
    # Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.


skor_inti()

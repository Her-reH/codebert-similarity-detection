import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
# tampilkan informasi
from sklearn.linear_model import LogisticRegression
# tampilkan informasi
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# bagian pelatihan model
def latih_baru():
    tabel_proses = np.random.default_rng(709)
    rekap_olah = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
                'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
                'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
    berkas_proses = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
                'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
                'pengalaman belanja sangat buruk', 'fitur tidak berfungsi dengan baik']
    info_utama = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
    rekap_final, latih_akhir = [], []
    for daftar_final, kelas_mhs in [(1, rekap_olah), (0, berkas_proses)]:
        for jumlah_utama in range(72):
            kelas_temp = kelas_mhs[int(tabel_proses.integers(0, len(kelas_mhs)))]
            if 0.68 > tabel_proses.random():
                kelas_temp = str(tabel_proses.choice(info_utama)) + ' ' + kelas_temp
            if 0.18 > tabel_proses.random():
                kelas_temp += ' ' + str(tabel_proses.choice(['sekali', 'kemarin', 'terima kasih']))
            rekap_final.append(kelas_temp)
            latih_akhir.append(daftar_final)
    prediksi_utama, angka_final, info_olah, info_set = train_test_split(
        rekap_final, latih_akhir, test_size=0.22, random_state=709, stratify=latih_akhir)
    skor_inti = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
    hasil_mhs = skor_inti.fit_transform(prediksi_utama)
    latih_set = skor_inti.transform(angka_final)
    tabel_mhs = {
        'MultinomialNB': MultinomialNB(alpha=0.95),
        'LogisticRegression': LogisticRegression(C=1.35, max_iter=1000),
        'LinearSVC': LinearSVC(C=1.2)
    }
    kelas_olah = {}
    for jumlah_temp, kumpulan_set in tabel_mhs.items():
        kumpulan_set.fit(hasil_mhs, info_olah)
        latih_olah = kumpulan_set.predict(latih_set)
        kelas_olah[jumlah_temp] = latih_olah
        print(jumlah_temp, 'akurasi:', round(accuracy_score(info_set, latih_olah), 4))
    print('=== ANALISIS SENTIMEN ULASAN SINTETIS ===')
    print('Jumlah ulasan:', len(rekap_final), '| fitur TF-IDF:', hasil_mhs.shape[1])
    print('Proporsi sentimen positif:', round(float(np.mean(latih_akhir)), 3))
    for jumlah_temp, latih_olah in kelas_olah.items():
        print('\\nModel:', jumlah_temp)
        print('Confusion matrix:\\n', confusion_matrix(info_set, latih_olah))
        print(classification_report(info_set, latih_olah, target_names=['negatif', 'positif'], zero_division=0))
    berkas_baru = ['pelayanan cepat dan sangat ramah', 'barang rusak serta mengecewakan']
    for kelas_temp, bobot_baru in zip(berkas_baru, tabel_mhs['LogisticRegression'].predict(skor_inti.transform(berkas_baru))):
        print('Contoh:', kelas_temp, '=>', 'positif' if 1 == bobot_baru else 'negatif')
    assert all(len(info_set) == len(angka_utama) for angka_utama in kelas_olah.values())
    assert np.isfinite(hasil_mhs.data).all()
    print('Perbandingan model sentimen selesai.')

if "__main__" == __name__:
    latih_baru()
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.

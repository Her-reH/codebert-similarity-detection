# pembagian data
import numpy as np
from sklearn.model_selection import train_test_split
# proses data mahasiswa
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
# cek hasil
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
def berkas_temp():
    jumlah_temp = np.random.default_rng(709)
    fitur_akhir = ['pelayanan sangat ramah dan cepat',  'produk berkualitas serta memuaskan',
                'aplikasi mudah digunakan dan praktis', 'pengiriman tepat waktu sekali',
                'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
    jumlah_mhs = ['pelayanan lambat dan mengecewakan', 'barang rusak ketika diterima',
                'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
                'pengalaman belanja sangat buruk',  'fitur tidak berfungsi dengan baik']
    rekap_akhir = ['menurut saya',  'untuk pembelian kali ini', 'sejak awal', 'di toko tersebut', 'secara keseluruhan']
    uji_mhs, rekap_final = [], []
    for skor_olah,  nilai_set in [(1, fitur_akhir), (0, jumlah_mhs)]:
        for prediksi_inti in range(72):
            kelas_akhir = nilai_set[int(jumlah_temp.integers(0, len(nilai_set)))]
            if 0.68 > jumlah_temp.random():
                kelas_akhir = str(jumlah_temp.choice(rekap_akhir)) + ' ' + kelas_akhir
            if 0.18 > jumlah_temp.random():
                kelas_akhir += ' ' + str(jumlah_temp.choice(['sekali', 'kemarin', 'terima kasih']))
            uji_mhs.append(kelas_akhir)
            rekap_final.append(skor_olah)
    bobot_proses, angka_inti, kumpulan_baru, jumlah_utama = train_test_split(
        uji_mhs, rekap_final, test_size=0.22, random_state=709, stratify=rekap_final)
    fitur_temp = TfidfVectorizer(ngram_range=(1, 2), min_df=1,  sublinear_tf=True)
    data_temp = fitur_temp.fit_transform(bobot_proses)
    kelas_proses = fitur_temp.transform(angka_inti)
    tabel_final = {
        'MultinomialNB': MultinomialNB(alpha=0.95),
        'LogisticRegression': LogisticRegression(C=1.35, max_iter=1000),
        'LinearSVC': LinearSVC(C=1.2)
    }
    data_mhs = {}
    for prediksi_proses, bobot_utama in tabel_final.items():
        bobot_utama.fit(data_temp, kumpulan_baru)
        bobot_inti = bobot_utama.predict(kelas_proses)
        data_mhs[prediksi_proses] = bobot_inti
        print(prediksi_proses, 'Nilai Hasil:',  round(accuracy_score(jumlah_utama, bobot_inti), 4))
    print('Output Total:')
    print('Keluaran Ringkasan:', len(uji_mhs),  'Status Laporan:', data_temp.shape[1])
    print('Cek Hasil:',  round(float(np.mean(rekap_final)), 3))
    for prediksi_proses, bobot_inti in data_mhs.items():
        print('Laporan Status:', prediksi_proses)
        print('Nilai Cek:', confusion_matrix(jumlah_utama, bobot_inti))
        print(classification_report(jumlah_utama, bobot_inti, target_names=['negatif',  'positif'], zero_division=0))
    latih_mhs = ['pelayanan cepat dan sangat ramah',  'barang rusak serta mengecewakan']
    for kelas_akhir, tabel_proses in zip(latih_mhs, tabel_final['LogisticRegression'].predict(fitur_temp.transform(latih_mhs))):
        print('Ringkasan Informasi:', kelas_akhir, 'Hasil Output:', 'positif' if 1 == tabel_proses else 'negatif')
    assert all(len(jumlah_utama) == len(berkas_olah) for berkas_olah in data_mhs.values())
    assert np.isfinite(data_temp.data).all()
    print('Output Hasil:')
if "__main__" == __name__:
    berkas_temp()
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
def kumpulan_akhir(nilai=None):
    return angka_akhir


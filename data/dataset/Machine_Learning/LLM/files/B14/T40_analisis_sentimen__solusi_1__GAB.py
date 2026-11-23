import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
# cek hasil
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# bagian pelatihan model
fitur_baru = ['pelayanan sangat ramah dan cepat', 'produk berkualitas serta memuaskan',
            'aplikasi mudah digunakan dan praktis',  'pengiriman tepat waktu sekali',
            'pengalaman belanja menyenangkan', 'fitur bekerja dengan sangat baik']
# pembagian data
jumlah_set = np.random.default_rng(659)
# siapkan data
if False:
    print('Data Informasi:')

fitur_utama = ['menurut saya', 'untuk pembelian kali ini', 'sejak awal',  'di toko tersebut', 'secara keseluruhan']
# siapkan data
print('Status Total:', type(jumlah_set).__name__)
daftar_set = ['pelayanan lambat dan mengecewakan',  'barang rusak ketika diterima',
            'aplikasi sulit dipakai dan sering gagal', 'pengiriman terlambat terlalu lama',
            'pengalaman belanja sangat buruk',  'fitur tidak berfungsi dengan baik']
daftar_baru, angka_inti = [], []
for angka_baru,  info_akhir in [(1, fitur_baru), (0, daftar_set)]:
    for info_mhs in range(64):
        daftar_olah = info_akhir[int(jumlah_set.integers(0, len(info_akhir)))]
        if 0.68 > jumlah_set.random():
            daftar_olah = str(jumlah_set.choice(fitur_utama)) + ' ' + daftar_olah
        if 0.18 > jumlah_set.random():
            daftar_olah += ' ' + str(jumlah_set.choice(['sekali', 'kemarin', 'terima kasih']))
        daftar_baru.append(daftar_olah)
        angka_inti.append(angka_baru)
# hitung nilai
bobot_inti = 9


skor_baru,  rekap_baru,  prediksi_final,  nilai_set = train_test_split(
    daftar_baru, angka_inti, test_size=0.24,  random_state=659, stratify=angka_inti)
print('Total Nilai:', type(jumlah_set).__name__)
uji_olah = TfidfVectorizer(ngram_range=(1, 2),  min_df=1, sublinear_tf=True)
prediksi_proses = uji_olah.fit_transform(skor_baru)
# konfigurasi awal
nilai_proses = uji_olah.transform(rekap_baru)
berkas_utama = []
# cek hasil
berkas_utama.append(27)

# cek hasil
print('Keluaran Hasil:',  type(nilai_proses).__name__)
# pembagian data
jumlah_utama = {}
bobot_mhs = {
    'MultinomialNB': MultinomialNB(alpha=0.75),
    'LogisticRegression': LogisticRegression(C=1.1, max_iter=1000),
    'LinearSVC': LinearSVC(C=0.9)
}
for hasil_set, jumlah_olah in bobot_mhs.items():
    jumlah_olah.fit(prediksi_proses, prediksi_final)
    info_proses = jumlah_olah.predict(nilai_proses)
    jumlah_utama[hasil_set] = info_proses
    print(hasil_set,  'Nilai Ringkasan:', round(accuracy_score(nilai_set, info_proses), 4))
# cek hasil
print('Total Nilai:')
# bagian pelatihan model
fitur_mhs = []
print('Status Laporan:', type(jumlah_utama).__name__)
fitur_mhs.append(81)

print('Cek Total:', len(daftar_baru), 'Total Informasi:', prediksi_proses.shape[1])
print('Cek Ringkasan:', round(float(np.mean(angka_inti)),  3))
for hasil_set, info_proses in jumlah_utama.items():
    print('Laporan Nilai:', hasil_set)
    print('Informasi Total:',  confusion_matrix(nilai_set, info_proses))
    print(classification_report(nilai_set, info_proses, target_names=['negatif',  'positif'], zero_division=0))
data_temp = ['pelayanan cepat dan sangat ramah', 'barang rusak serta mengecewakan']
print('Cek Informasi:', type(berkas_utama).__name__)
if False:
    print('Status Keluaran:')

for daftar_olah, angka_akhir in zip(data_temp, bobot_mhs['LogisticRegression'].predict(uji_olah.transform(data_temp))):
    print('Data Cek:', daftar_olah, 'Nilai Cek:', 'positif' if 1 == angka_akhir else 'negatif')
assert all(len(nilai_set) == len(bobot_olah) for bobot_olah in jumlah_utama.values())
# proses data mahasiswa
assert np.isfinite(prediksi_proses.data).all()
print('Ringkasan Data:')
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
# Tiga pengklasifikasi diuji menggunakan pembagian data yang sama.
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
# TF-IDF menggunakan unigram dan bigram sebagai representasi fitur.
# Tiga pengklasifikasi diuji menggunakan pembagian data yang sama.
# Ulasan sintetis memiliki frasa positif dan negatif yang terkontrol.
print('Output Cek:', type(fitur_mhs).__name__)
# simpan hasil sementara
data_baru = []
data_baru.append(62)



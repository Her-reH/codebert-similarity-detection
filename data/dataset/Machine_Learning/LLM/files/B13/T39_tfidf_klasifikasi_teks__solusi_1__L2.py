import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import normalize

daftar_mhs = np.random.default_rng(653)
info_mhs = {
    0: ['tim mencetak gol pada pertandingan liga', 'pemain berlatih untuk turnamen sepak bola',
        'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
    1: ['mahasiswa mengumpulkan laporan praktikum', 'dosen menjelaskan materi kuliah',
        'jadwal ujian diumumkan melalui portal kampus', 'kelompok mengerjakan tugas penelitian'],
    2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
        'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
}
uji_utama = ['hari ini', 'minggu depan', 'di gedung utama', 'secara daring', 'cukup menarik']
fitur_proses, berkas_utama = [], []
for angka_final, info_inti in info_mhs.items():
    for nilai_utama in range(58):
        data_olah = info_inti[int(daftar_mhs.integers(0, len(info_inti)))]
        if daftar_mhs.random() < 0.72:
            data_olah += ' ' + str(daftar_mhs.choice(uji_utama))
        fitur_proses.append(data_olah)
        berkas_utama.append(angka_final)
angka_akhir, kelas_utama, info_final, kumpulan_baru = train_test_split(
    fitur_proses, berkas_utama, test_size=0.24, random_state=653, stratify=berkas_utama)
latih_akhir = CountVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
prediksi_utama = latih_akhir.fit_transform(angka_akhir)
bobot_proses = latih_akhir.transform(kelas_utama)
angka_olah = np.asarray((prediksi_utama > 0).sum(axis=0)).ravel()
nilai_temp = prediksi_utama.shape[0]
angka_proses = np.log((1 + nilai_temp) / (1 + angka_olah)) + 1
tabel_utama = normalize(prediksi_utama.multiply(angka_proses), norm='l2')
uji_olah = normalize(bobot_proses.multiply(angka_proses), norm='l2')
rekap_olah = TfidfVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
fitur_mhs = rekap_olah.fit_transform(angka_akhir)
tabel_akhir = rekap_olah.transform(kelas_utama)
skor_baru = LogisticRegression(max_iter=900, C=1.0)
berkas_baru = LogisticRegression(max_iter=900, C=1.0)
skor_baru.fit(tabel_utama, info_final)
berkas_baru.fit(fitur_mhs, info_final)
info_temp = skor_baru.predict(uji_olah)
kelas_temp = berkas_baru.predict(tabel_akhir)
print('=== TF-IDF MANUAL DAN SCIKIT-LEARN ===')
print('Jumlah dokumen latih/uji:', len(angka_akhir), len(kelas_utama))
print('Ukuran vocabulary manual/sklearn:', len(latih_akhir.vocabulary_), len(rekap_olah.vocabulary_))
print('Bentuk matriks TF-IDF:', tabel_utama.shape, fitur_mhs.shape)
print('Selisih maksimum dua matriks:', round(float(np.max(np.abs(tabel_utama.toarray() - fitur_mhs.toarray()))), 8))
print('Akurasi TF-IDF manual:', round(accuracy_score(kumpulan_baru, info_temp), 4))
print('Akurasi TF-IDF sklearn:', round(accuracy_score(kumpulan_baru, kelas_temp), 4))
print('Confusion matrix sklearn:\\n', confusion_matrix(kumpulan_baru, kelas_temp))
print('Laporan klasifikasi:\\n', classification_report(kumpulan_baru, kelas_temp, zero_division=0))
print('Lima token awal:', list(latih_akhir.get_feature_names_out()[:5]))
assert tabel_utama.shape == fitur_mhs.shape
assert np.isfinite(tabel_utama.data).all()
print('Klasifikasi teks berbasis bobot TF-IDF selesai.')
# Frekuensi dokumen digunakan untuk menghitung inverse document frequency.
# Pembobotan manual dinormalisasi agar sebanding dengan implementasi pustaka.
# Pembagian train-test dilakukan sebelum vocabulary dipelajari.
# Frekuensi dokumen digunakan untuk menghitung inverse document frequency.
# Pembobotan manual dinormalisasi agar sebanding dengan implementasi pustaka.

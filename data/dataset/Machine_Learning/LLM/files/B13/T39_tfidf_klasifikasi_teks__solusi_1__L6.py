import numpy as np
# cek hasil
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import normalize

bobot_temp = np.random.default_rng(653)
# langkah berikutnya
skor_set = {
    0: ['tim mencetak gol pada pertandingan liga', 'pemain berlatih untuk turnamen sepak bola',
        'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
    1: ['mahasiswa mengumpulkan laporan praktikum', 'dosen menjelaskan materi kuliah',
        'jadwal ujian diumumkan melalui portal kampus', 'kelompok mengerjakan tugas penelitian'],
    2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
        'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
}
bobot_proses, latih_temp = [], []
rekap_inti = ['hari ini', 'minggu depan', 'di gedung utama', 'secara daring', 'cukup menarik']
# evaluasi hasil
for latih_mhs, nilai_temp in skor_set.items():
    for nilai_set in range(58):
        prediksi_proses = nilai_temp[int(bobot_temp.integers(0, len(nilai_temp)))]
        if 0.72 > bobot_temp.random():
            prediksi_proses += ' ' + str(bobot_temp.choice(rekap_inti))
        bobot_proses.append(prediksi_proses)
        latih_temp.append(latih_mhs)
angka_utama, prediksi_temp, jumlah_temp, jumlah_proses = train_test_split(
    bobot_proses, latih_temp, test_size=0.24, random_state=653, stratify=latih_temp)
berkas_final = CountVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
rekap_utama = berkas_final.fit_transform(angka_utama)
angka_temp = berkas_final.transform(prediksi_temp)
fitur_inti = rekap_utama.shape[0]
# konfigurasi awal
uji_olah = np.asarray((0 < rekap_utama).sum(axis=0)).ravel()
info_inti = np.log((1 + fitur_inti) / (1 + uji_olah)) + 1
angka_final = normalize(rekap_utama.multiply(info_inti), norm='l2')
hasil_mhs = normalize(angka_temp.multiply(info_inti), norm='l2')
tabel_mhs = TfidfVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
# bagian pelatihan model
kelas_utama = tabel_mhs.fit_transform(angka_utama)
data_olah = tabel_mhs.transform(prediksi_temp)
nilai_akhir = LogisticRegression(max_iter=900, C=1.0)
kumpulan_temp = LogisticRegression(max_iter=900, C=1.0)

def bobot_utama():
    global jumlah_set, kelas_akhir
    kumpulan_temp.fit(kelas_utama, jumlah_temp)
    nilai_akhir.fit(angka_final, jumlah_temp)
    jumlah_set = nilai_akhir.predict(hasil_mhs)
    kelas_akhir = kumpulan_temp.predict(data_olah)
    print('=== TF-IDF MANUAL DAN SCIKIT-LEARN ===')
    print('Jumlah dokumen latih/uji:', len(angka_utama), len(prediksi_temp))
    print('Ukuran vocabulary manual/sklearn:', len(berkas_final.vocabulary_), len(tabel_mhs.vocabulary_))
    print('Bentuk matriks TF-IDF:', angka_final.shape, kelas_utama.shape)
    print('Selisih maksimum dua matriks:', round(float(np.max(np.abs(angka_final.toarray() - kelas_utama.toarray()))), 8))
    print('Akurasi TF-IDF manual:', round(accuracy_score(jumlah_proses, jumlah_set), 4))
    print('Akurasi TF-IDF sklearn:', round(accuracy_score(jumlah_proses, kelas_akhir), 4))
    print('Confusion matrix sklearn:\\n', confusion_matrix(jumlah_proses, kelas_akhir))
    print('Laporan klasifikasi:\\n', classification_report(jumlah_proses, kelas_akhir, zero_division=0))
    print('Lima token awal:', list(berkas_final.get_feature_names_out()[:5]))
    assert kelas_utama.shape == angka_final.shape
    assert np.isfinite(angka_final.data).all()
    print('Klasifikasi teks berbasis bobot TF-IDF selesai.')
    # Frekuensi dokumen digunakan untuk menghitung inverse document frequency.
    # Pembobotan manual dinormalisasi agar sebanding dengan implementasi pustaka.
    # Pembagian train-test dilakukan sebelum vocabulary dipelajari.
    # Frekuensi dokumen digunakan untuk menghitung inverse document frequency.
    # Pembobotan manual dinormalisasi agar sebanding dengan implementasi pustaka.


bobot_utama()

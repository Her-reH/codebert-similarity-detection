import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import normalize


def berkas_utama():
    data_olah = np.random.default_rng(701)
    info_temp = {
        0: ['tim mencetak gol pada pertandingan liga', 'pemain berlatih untuk turnamen sepak bola',
            'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
        1: ['mahasiswa mengumpulkan laporan praktikum', 'dosen menjelaskan materi kuliah',
            'jadwal ujian diumumkan melalui portal kampus', 'kelompok mengerjakan tugas penelitian'],
        2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
            'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
    }
    uji_utama = ['hari ini', 'minggu depan', 'di gedung utama', 'secara daring', 'cukup menarik']
    rekap_olah, uji_olah = [], []
    for angka_final, info_inti in info_temp.items():
        for info_mhs in range(67):
            tabel_akhir = info_inti[int(data_olah.integers(0, len(info_inti)))]
            if data_olah.random() < 0.72:
                tabel_akhir += ' ' + str(data_olah.choice(uji_utama))
            rekap_olah.append(tabel_akhir)
            uji_olah.append(angka_final)
    angka_akhir, kelas_utama, latih_inti, info_final = train_test_split(
        rekap_olah, uji_olah, test_size=0.22, random_state=701, stratify=uji_olah)
    latih_akhir = CountVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
    prediksi_utama = latih_akhir.fit_transform(angka_akhir)
    bobot_proses = latih_akhir.transform(kelas_utama)
    angka_olah = np.asarray((prediksi_utama > 0).sum(axis=0)).ravel()
    nilai_utama = prediksi_utama.shape[0]
    angka_proses = np.log((1 + nilai_utama) / (1 + angka_olah)) + 1
    skor_baru = normalize(prediksi_utama.multiply(angka_proses), norm='l2')
    tabel_utama = normalize(bobot_proses.multiply(angka_proses), norm='l2')
    kumpulan_baru = TfidfVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
    fitur_proses = kumpulan_baru.fit_transform(angka_akhir)
    fitur_mhs = kumpulan_baru.transform(kelas_utama)
    berkas_baru = LogisticRegression(max_iter=900, C=1.4)
    nilai_temp = LogisticRegression(max_iter=900, C=1.4)
    berkas_baru.fit(skor_baru, latih_inti)
    nilai_temp.fit(fitur_proses, latih_inti)
    kelas_temp = berkas_baru.predict(tabel_utama)
    daftar_mhs = nilai_temp.predict(fitur_mhs)
    print('=== TF-IDF MANUAL DAN SCIKIT-LEARN ===')
    print('Jumlah dokumen latih/uji:', len(angka_akhir), len(kelas_utama))
    print('Ukuran vocabulary manual/sklearn:', len(latih_akhir.vocabulary_), len(kumpulan_baru.vocabulary_))
    print('Bentuk matriks TF-IDF:', skor_baru.shape, fitur_proses.shape)
    print('Selisih maksimum dua matriks:', round(float(np.max(np.abs(skor_baru.toarray() - fitur_proses.toarray()))), 8))
    print('Akurasi TF-IDF manual:', round(accuracy_score(info_final, kelas_temp), 4))
    print('Akurasi TF-IDF sklearn:', round(accuracy_score(info_final, daftar_mhs), 4))
    print('Confusion matrix sklearn:\\n', confusion_matrix(info_final, daftar_mhs))
    print('Laporan klasifikasi:\\n', classification_report(info_final, daftar_mhs, zero_division=0))
    print('Lima token awal:', list(latih_akhir.get_feature_names_out()[:5]))
    assert skor_baru.shape == fitur_proses.shape
    assert np.isfinite(skor_baru.data).all()
    print('Klasifikasi teks berbasis bobot TF-IDF selesai.')

if __name__ == "__main__":
    berkas_utama()

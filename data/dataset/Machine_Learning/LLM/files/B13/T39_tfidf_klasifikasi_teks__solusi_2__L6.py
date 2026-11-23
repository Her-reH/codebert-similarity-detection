import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
# cek hasil
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import normalize


def hasil_olah():
    bobot_utama = np.random.default_rng(701)
    angka_utama = {
        0: ['tim mencetak gol pada pertandingan liga', 'pemain berlatih untuk turnamen sepak bola',
            'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
        1: ['mahasiswa mengumpulkan laporan praktikum', 'dosen menjelaskan materi kuliah',
            'jadwal ujian diumumkan melalui portal kampus', 'kelompok mengerjakan tugas penelitian'],
        2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
            'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
    }
    angka_inti = ['hari ini', 'minggu depan', 'di gedung utama', 'secara daring', 'cukup menarik']
    rekap_inti, jumlah_temp = [], []
    for berkas_olah, hasil_akhir in angka_utama.items():
        for prediksi_temp in range(67):
            info_inti = hasil_akhir[int(bobot_utama.integers(0, len(hasil_akhir)))]
            if 0.72 > bobot_utama.random():
                info_inti += ' ' + str(bobot_utama.choice(angka_inti))
            rekap_inti.append(info_inti)
            jumlah_temp.append(berkas_olah)
    info_final, berkas_final, nilai_akhir, hasil_mhs = train_test_split(
        rekap_inti, jumlah_temp, test_size=0.22, random_state=701, stratify=jumlah_temp)
    bobot_temp = CountVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
    daftar_proses = bobot_temp.fit_transform(info_final)
    nilai_baru = bobot_temp.transform(berkas_final)
    uji_inti = np.asarray((0 < daftar_proses).sum(axis=0)).ravel()
    kumpulan_inti = daftar_proses.shape[0]
    fitur_set = np.log((1 + kumpulan_inti) / (1 + uji_inti)) + 1
    skor_proses = normalize(daftar_proses.multiply(fitur_set), norm='l2')
    prediksi_mhs = normalize(nilai_baru.multiply(fitur_set), norm='l2')
    angka_mhs = TfidfVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
    uji_olah = angka_mhs.fit_transform(info_final)
    rekap_utama = angka_mhs.transform(berkas_final)
    info_mhs = LogisticRegression(max_iter=900, C=1.4)
    latih_final = LogisticRegression(max_iter=900, C=1.4)
    info_mhs.fit(skor_proses, nilai_akhir)
    latih_final.fit(uji_olah, nilai_akhir)
    nilai_temp = info_mhs.predict(prediksi_mhs)
    latih_mhs = latih_final.predict(rekap_utama)
    print('=== TF-IDF MANUAL DAN SCIKIT-LEARN ===')
    print('Jumlah dokumen latih/uji:', len(info_final), len(berkas_final))
    print('Ukuran vocabulary manual/sklearn:', len(bobot_temp.vocabulary_), len(angka_mhs.vocabulary_))
    print('Bentuk matriks TF-IDF:', skor_proses.shape, uji_olah.shape)
    print('Selisih maksimum dua matriks:', round(float(np.max(np.abs(skor_proses.toarray() - uji_olah.toarray()))), 8))
    print('Akurasi TF-IDF manual:', round(accuracy_score(hasil_mhs, nilai_temp), 4))
    print('Akurasi TF-IDF sklearn:', round(accuracy_score(hasil_mhs, latih_mhs), 4))
    print('Confusion matrix sklearn:\\n', confusion_matrix(hasil_mhs, latih_mhs))
    print('Laporan klasifikasi:\\n', classification_report(hasil_mhs, latih_mhs, zero_division=0))
    print('Lima token awal:', list(bobot_temp.get_feature_names_out()[:5]))
    assert uji_olah.shape == skor_proses.shape
    assert np.isfinite(skor_proses.data).all()
    print('Klasifikasi teks berbasis bobot TF-IDF selesai.')

if "__main__" == __name__:
    hasil_olah()

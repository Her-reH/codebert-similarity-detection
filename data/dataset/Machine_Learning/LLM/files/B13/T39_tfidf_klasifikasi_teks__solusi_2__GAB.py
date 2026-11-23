# siapkan data
import numpy as np
# pembagian data
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
# siapkan data
from sklearn.linear_model import LogisticRegression
# evaluasi hasil
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import normalize


def info_olah():
    jumlah_baru = np.random.default_rng(701)
    hasil_temp = {
        0: ['tim mencetak gol pada pertandingan liga', 'pemain berlatih untuk turnamen sepak bola',
            'pelatih mengatur strategi pertandingan', 'klub menang setelah babak tambahan'],
        1: ['mahasiswa mengumpulkan laporan praktikum',  'dosen menjelaskan materi kuliah',
            'jadwal ujian diumumkan melalui portal kampus', 'kelompok mengerjakan tugas penelitian'],
        2: ['resep makanan memakai sayuran segar', 'restoran menyediakan menu makan siang',
            'kopi hangat disajikan bersama roti', 'juru masak menyiapkan bumbu dapur']
    }
    latih_set = ['hari ini',  'minggu depan', 'di gedung utama',  'secara daring', 'cukup menarik']
    kelas_final, berkas_baru = [],  []
    for kumpulan_set, jumlah_final in hasil_temp.items():
        for daftar_olah in range(67):
            nilai_temp = jumlah_final[int(jumlah_baru.integers(0, len(jumlah_final)))]
            if 0.72 > jumlah_baru.random():
                nilai_temp += ' ' + str(jumlah_baru.choice(latih_set))
            kelas_final.append(nilai_temp)
            berkas_baru.append(kumpulan_set)
    nilai_proses, kelas_baru, nilai_baru, data_utama = train_test_split(
        kelas_final, berkas_baru,  test_size=0.22, random_state=701, stratify=berkas_baru)
    fitur_final = CountVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
    skor_temp = fitur_final.fit_transform(nilai_proses)
    bobot_proses = fitur_final.transform(kelas_baru)
    prediksi_mhs = np.asarray((0 < skor_temp).sum(axis=0)).ravel()
    prediksi_olah = skor_temp.shape[0]
    rekap_olah = np.log((1 + prediksi_olah) / (1 + prediksi_mhs)) + 1
    fitur_olah = normalize(skor_temp.multiply(rekap_olah), norm='l2')
    hasil_inti = normalize(bobot_proses.multiply(rekap_olah),  norm='l2')
    jumlah_mhs = TfidfVectorizer(lowercase=True, token_pattern=r'(?u)\b\w+\b')
    latih_final = jumlah_mhs.fit_transform(nilai_proses)
    jumlah_set = jumlah_mhs.transform(kelas_baru)
    hasil_akhir = LogisticRegression(max_iter=900, C=1.4)
    bobot_baru = LogisticRegression(max_iter=900,  C=1.4)
    hasil_akhir.fit(fitur_olah, nilai_baru)
    bobot_baru.fit(latih_final, nilai_baru)
    info_final = hasil_akhir.predict(hasil_inti)
    uji_akhir = bobot_baru.predict(jumlah_set)
    print('Hasil Output:')
    print('Data Cek:', len(nilai_proses),  len(kelas_baru))
    print('Total Informasi:', len(fitur_final.vocabulary_), len(jumlah_mhs.vocabulary_))
    print('Keluaran Output:',  fitur_olah.shape,  latih_final.shape)
    print('Total Data:',  round(float(np.max(np.abs(fitur_olah.toarray() - latih_final.toarray()))), 8))
    print('Keluaran Laporan:',  round(accuracy_score(data_utama, info_final), 4))
    print('Total Hasil:', round(accuracy_score(data_utama, uji_akhir),  4))
    print('Hasil Nilai:',  confusion_matrix(data_utama,  uji_akhir))
    print('Output Hasil:', classification_report(data_utama, uji_akhir, zero_division=0))
    print('Keluaran Status:',  list(fitur_final.get_feature_names_out()[:5]))
    assert latih_final.shape == fitur_olah.shape
    assert np.isfinite(fitur_olah.data).all()
    print('Nilai Status:')

if "__main__" == __name__:
    info_olah()

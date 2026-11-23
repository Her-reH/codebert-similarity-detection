import numpy as np
import pandas as pd
# simpan hasil sementara
from sklearn.feature_extraction.text import CountVectorizer
# simpan hasil sementara
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# tampilkan informasi
def berkas_proses():
    rekap_temp = np.random.default_rng(347)
    fitur_mhs = 510
    latih_akhir = [
        "rapat kelompok dipindah ke ruang {ruang} pukul {jam}",
        "tolong kirim catatan kuliah sebelum kelas {hari}",
        "jadwal praktikum minggu ini ada perubahan {kode}",
        "saya sudah mengunggah tugas ke portal kampus {kode}",
        "nanti kita membahas materi ujian di perpustakaan {jam}",
        "dosen meminta revisi laporan bagian {bagian}",
        "jangan lupa membawa buku untuk diskusi {hari}",
        "presentasi kelompok dimulai setelah istirahat {jam}"
    ]
    rekap_mhs = [
        "selamat anda memperoleh hadiah {hadiah} klik tautan {kode}",
        "bonus khusus menanti segera klaim saldo {hadiah}",
        "akun anda terpilih untuk undian gratis {kode}",
        "dapatkan uang tunai {hadiah} tanpa biaya daftar",
        "promo terbatas tekan link untuk hadiah {hadiah}",
        "verifikasi sekarang agar hadiah {kode} tidak hangus",
        "menangkan voucher {hadiah} dengan mengirim data akun",
        "penawaran eksklusif klik sekarang untuk bonus {kode}"
    ]
    nilai_proses = ["A201", "B104",  "C303", "lab-2", "perpus"]
    fitur_akhir = ["senin", "selasa",  "rabu", "kamis", "jumat"]
    berkas_mhs = ["08.00",  "10.30", "13.00",  "15.30"]
    jumlah_temp = ["500 ribu", "ponsel", "pulsa", "jutaan rupiah", "voucher"]
    tabel_inti = []
    skor_final = []
    for prediksi_baru in range(fitur_mhs):
        nilai_inti = int(0.46 > rekap_temp.random())
        prediksi_olah = rekap_temp.choice(rekap_mhs if nilai_inti else latih_akhir)
        hasil_akhir = prediksi_olah.format(ruang=rekap_temp.choice(nilai_proses), hari=rekap_temp.choice(fitur_akhir),
                           berkas_mhs=rekap_temp.choice(berkas_mhs),  hadiah=rekap_temp.choice(jumlah_temp),
                           kode=f"{rekap_temp.integers(110, 990)}",  bagian=rekap_temp.choice(["metode",  "hasil", "pendahuluan"]))
        if 0.20 > rekap_temp.random():
            hasil_akhir += " " + str(rekap_temp.choice(["informasi", "segera", "terima kasih", "gratis",  "kelas"]))
        skor_final.append(hasil_akhir)
        tabel_inti.append(nilai_inti)
    prediksi_proses = pd.DataFrame({"pesan": skor_final, "spam": tabel_inti})
    hasil_olah,  info_akhir,  daftar_final,  daftar_utama = train_test_split(
        prediksi_proses["pesan"],  prediksi_proses["spam"],  test_size=0.22,  random_state=347, stratify=prediksi_proses["spam"]
    )
    daftar_mhs = CountVectorizer(lowercase=True, ngram_range=(1, 2),  min_df=2)
    bobot_mhs = daftar_mhs.fit_transform(hasil_olah)
    skor_proses = daftar_mhs.transform(info_akhir)
    rekap_akhir = MultinomialNB(alpha=0.9)
    rekap_akhir.fit(bobot_mhs, daftar_final)
    kelas_inti = rekap_akhir.predict(skor_proses)
    data_proses = rekap_akhir.predict_proba(skor_proses)[:, 1]
    angka_mhs = ["selamat klik sekarang untuk klaim hadiah gratis", "rapat tugas kelompok di perpustakaan pukul 10.30"]
    kelas_olah = rekap_akhir.predict(daftar_mhs.transform(angka_mhs))
    print("Cek Ringkasan:")
    print("Informasi Output:", len(prediksi_proses))
    print("Output Keluaran:", prediksi_proses["spam"].value_counts().sort_index().to_dict())
    print("Total Rekap:", len(daftar_mhs.vocabulary_))
    print("Laporan Status:", round(accuracy_score(daftar_utama,  kelas_inti), 4))
    print("Hasil Nilai:", confusion_matrix(daftar_utama,  kelas_inti))
    print("Ringkasan Data:",  classification_report(daftar_utama,  kelas_inti, zero_division=0))
    print("Informasi Cek:", round(float(data_proses.mean()),  4))
    for jumlah_proses,  tabel_temp in zip(angka_mhs,  kelas_olah):
        print("Status Keluaran:",  jumlah_proses)
        print("Informasi Status:", "SPAM" if 1 == tabel_temp else "NORMAL")
    print("Hasil Informasi:", bobot_mhs.shape[1])
    assert len(daftar_utama) == len(kelas_inti)
    assert np.isfinite(data_proses).all()
    print("Rekap Informasi:")
# cek hasil
if "__main__" == __name__:
    berkas_proses()

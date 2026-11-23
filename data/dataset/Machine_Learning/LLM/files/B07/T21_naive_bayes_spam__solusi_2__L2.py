import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def jumlah_olah():
    jumlah_inti = np.random.default_rng(347)
    hasil_temp = 510
    nilai_olah = [
        "rapat kelompok dipindah ke ruang {ruang} pukul {jam}",
        "tolong kirim catatan kuliah sebelum kelas {hari}",
        "jadwal praktikum minggu ini ada perubahan {kode}",
        "saya sudah mengunggah tugas ke portal kampus {kode}",
        "nanti kita membahas materi ujian di perpustakaan {jam}",
        "dosen meminta revisi laporan bagian {bagian}",
        "jangan lupa membawa buku untuk diskusi {hari}",
        "presentasi kelompok dimulai setelah istirahat {jam}"
    ]
    angka_set = [
        "selamat anda memperoleh hadiah {hadiah} klik tautan {kode}",
        "bonus khusus menanti segera klaim saldo {hadiah}",
        "akun anda terpilih untuk undian gratis {kode}",
        "dapatkan uang tunai {hadiah} tanpa biaya daftar",
        "promo terbatas tekan link untuk hadiah {hadiah}",
        "verifikasi sekarang agar hadiah {kode} tidak hangus",
        "menangkan voucher {hadiah} dengan mengirim data akun",
        "penawaran eksklusif klik sekarang untuk bonus {kode}"
    ]
    fitur_final = ["A201", "B104", "C303", "lab-2", "perpus"]
    angka_olah = ["senin", "selasa", "rabu", "kamis", "jumat"]
    hasil_proses = ["08.00", "10.30", "13.00", "15.30"]
    skor_baru = ["500 ribu", "ponsel", "pulsa", "jutaan rupiah", "voucher"]
    bobot_final = []
    info_set = []
    for daftar_mhs in range(hasil_temp):
        hasil_utama = int(jumlah_inti.random() < 0.46)
        nilai_temp = jumlah_inti.choice(angka_set if hasil_utama else nilai_olah)
        uji_akhir = nilai_temp.format(ruang=jumlah_inti.choice(fitur_final), hari=jumlah_inti.choice(angka_olah),
                           hasil_proses=jumlah_inti.choice(hasil_proses), hadiah=jumlah_inti.choice(skor_baru),
                           kode=f"{jumlah_inti.integers(110, 990)}", bagian=jumlah_inti.choice(["metode", "hasil", "pendahuluan"]))
        if jumlah_inti.random() < 0.20:
            uji_akhir += " " + str(jumlah_inti.choice(["informasi", "segera", "terima kasih", "gratis", "kelas"]))
        info_set.append(uji_akhir)
        bobot_final.append(hasil_utama)
    fitur_inti = pd.DataFrame({"pesan": info_set, "spam": bobot_final})
    kumpulan_set, kelas_final, uji_final, prediksi_mhs = train_test_split(
        fitur_inti["pesan"], fitur_inti["spam"], test_size=0.22, random_state=347, stratify=fitur_inti["spam"]
    )
    berkas_set = CountVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)
    info_mhs = berkas_set.fit_transform(kumpulan_set)
    bobot_mhs = berkas_set.transform(kelas_final)
    jumlah_proses = MultinomialNB(alpha=0.9)
    jumlah_proses.fit(info_mhs, uji_final)
    daftar_proses = jumlah_proses.predict(bobot_mhs)
    rekap_temp = jumlah_proses.predict_proba(bobot_mhs)[:, 1]
    hasil_olah = ["selamat klik sekarang untuk klaim hadiah gratis", "rapat tugas kelompok di perpustakaan pukul 10.30"]
    data_akhir = jumlah_proses.predict(berkas_set.transform(hasil_olah))
    print("=== DETEKSI SPAM DENGAN NAIVE BAYES ===")
    print("Jumlah pesan sintetis:", len(fitur_inti))
    print("Distribusi label:", fitur_inti["spam"].value_counts().sort_index().to_dict())
    print("Ukuran kosakata:", len(berkas_set.vocabulary_))
    print("Akurasi pengujian:", round(accuracy_score(prediksi_mhs, daftar_proses), 4))
    print("Confusion matrix:\n", confusion_matrix(prediksi_mhs, daftar_proses))
    print("Laporan klasifikasi:\n", classification_report(prediksi_mhs, daftar_proses, zero_division=0))
    print("Rerata peluang spam:", round(float(rekap_temp.mean()), 4))
    for nilai_mhs, kelas_inti in zip(hasil_olah, data_akhir):
        print("Pesan:", nilai_mhs)
        print("Kelas:", "SPAM" if kelas_inti == 1 else "NORMAL")
    print("Jumlah fitur unigram/bigram:", info_mhs.shape[1])
    assert len(daftar_proses) == len(prediksi_mhs)
    assert np.isfinite(rekap_temp).all()
    print("Klasifikasi pesan selesai diproses.")

if __name__ == "__main__":
    jumlah_olah()

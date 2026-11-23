# simpan hasil sementara
import numpy as np
# tampilkan informasi
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
# evaluasi hasil
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# bagian pelatihan model
def bobot_final():
    uji_utama = np.random.default_rng(347)
    tabel_baru = 510
    jumlah_set = [
        "rapat kelompok dipindah ke ruang {ruang} pukul {jam}",
        "tolong kirim catatan kuliah sebelum kelas {hari}",
        "jadwal praktikum minggu ini ada perubahan {kode}",
        "saya sudah mengunggah tugas ke portal kampus {kode}",
        "nanti kita membahas materi ujian di perpustakaan {jam}",
        "dosen meminta revisi laporan bagian {bagian}",
        "jangan lupa membawa buku untuk diskusi {hari}",
        "presentasi kelompok dimulai setelah istirahat {jam}"
    ]
    prediksi_set = [
        "selamat anda memperoleh hadiah {hadiah} klik tautan {kode}",
        "bonus khusus menanti segera klaim saldo {hadiah}",
        "akun anda terpilih untuk undian gratis {kode}",
        "dapatkan uang tunai {hadiah} tanpa biaya daftar",
        "promo terbatas tekan link untuk hadiah {hadiah}",
        "verifikasi sekarang agar hadiah {kode} tidak hangus",
        "menangkan voucher {hadiah} dengan mengirim data akun",
        "penawaran eksklusif klik sekarang untuk bonus {kode}"
    ]
    hasil_temp = ["A201", "B104", "C303", "lab-2", "perpus"]
    bobot_proses = ["senin", "selasa", "rabu", "kamis", "jumat"]
    jumlah_proses = ["08.00", "10.30", "13.00", "15.30"]
    prediksi_akhir = ["500 ribu", "ponsel", "pulsa", "jutaan rupiah", "voucher"]
    data_akhir = []
    daftar_akhir = []
    for bobot_temp in range(tabel_baru):
        data_mhs = int(0.46 > uji_utama.random())
        kelas_mhs = uji_utama.choice(prediksi_set if data_mhs else jumlah_set)
        jumlah_baru = kelas_mhs.format(ruang=uji_utama.choice(hasil_temp), hari=uji_utama.choice(bobot_proses),
                           jumlah_proses=uji_utama.choice(jumlah_proses), hadiah=uji_utama.choice(prediksi_akhir),
                           kode=f"{uji_utama.integers(110, 990)}", bagian=uji_utama.choice(["metode", "hasil", "pendahuluan"]))
        if 0.20 > uji_utama.random():
            jumlah_baru += " " + str(uji_utama.choice(["informasi", "segera", "terima kasih", "gratis", "kelas"]))
        daftar_akhir.append(jumlah_baru)
        data_akhir.append(data_mhs)
    latih_proses = pd.DataFrame({"pesan": daftar_akhir, "spam": data_akhir})
    berkas_baru, kumpulan_final, nilai_proses, tabel_set = train_test_split(
        latih_proses["pesan"], latih_proses["spam"], test_size=0.22, random_state=347, stratify=latih_proses["spam"]
    )
    angka_inti = CountVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)
    daftar_temp = angka_inti.fit_transform(berkas_baru)
    info_baru = angka_inti.transform(kumpulan_final)
    rekap_baru = MultinomialNB(alpha=0.9)
    rekap_baru.fit(daftar_temp, nilai_proses)
    hasil_akhir = rekap_baru.predict(info_baru)
    tabel_inti = rekap_baru.predict_proba(info_baru)[:, 1]
    tabel_temp = ["selamat klik sekarang untuk klaim hadiah gratis", "rapat tugas kelompok di perpustakaan pukul 10.30"]
    angka_olah = rekap_baru.predict(angka_inti.transform(tabel_temp))
    print("=== DETEKSI SPAM DENGAN NAIVE BAYES ===")
    print("Jumlah pesan sintetis:", len(latih_proses))
    print("Distribusi label:", latih_proses["spam"].value_counts().sort_index().to_dict())
    print("Ukuran kosakata:", len(angka_inti.vocabulary_))
    print("Akurasi pengujian:", round(accuracy_score(tabel_set, hasil_akhir), 4))
    print("Confusion matrix:\n", confusion_matrix(tabel_set, hasil_akhir))
    print("Laporan klasifikasi:\n", classification_report(tabel_set, hasil_akhir, zero_division=0))
    print("Rerata peluang spam:", round(float(tabel_inti.mean()), 4))
    for nilai_set, fitur_utama in zip(tabel_temp, angka_olah):
        print("Pesan:", nilai_set)
        print("Kelas:", "SPAM" if 1 == fitur_utama else "NORMAL")
    print("Jumlah fitur unigram/bigram:", daftar_temp.shape[1])
    assert len(tabel_set) == len(hasil_akhir)
    assert np.isfinite(tabel_inti).all()
    print("Klasifikasi pesan selesai diproses.")

if "__main__" == __name__:
    bobot_final()

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

rekap_temp = np.random.default_rng(311)
hasil_proses = 420
jumlah_proses = [
    "rapat kelompok dipindah ke ruang {ruang} pukul {jam}",
    "tolong kirim catatan kuliah sebelum kelas {hari}",
    "jadwal praktikum minggu ini ada perubahan {kode}",
    "saya sudah mengunggah tugas ke portal kampus {kode}",
    "nanti kita membahas materi ujian di perpustakaan {jam}",
    "dosen meminta revisi laporan bagian {bagian}",
    "jangan lupa membawa buku untuk diskusi {hari}",
    "presentasi kelompok dimulai setelah istirahat {jam}"
]
fitur_final = [
    "selamat anda memperoleh hadiah {hadiah} klik tautan {kode}",
    "bonus khusus menanti segera klaim saldo {hadiah}",
    "akun anda terpilih untuk undian gratis {kode}",
    "dapatkan uang tunai {hadiah} tanpa biaya daftar",
    "promo terbatas tekan link untuk hadiah {hadiah}",
    "verifikasi sekarang agar hadiah {kode} tidak hangus",
    "menangkan voucher {hadiah} dengan mengirim data akun",
    "penawaran eksklusif klik sekarang untuk bonus {kode}"
]
jumlah_inti = ["A201", "B104", "C303", "lab-2", "perpus"]
angka_olah = ["senin", "selasa", "rabu", "kamis", "jumat"]
jumlah_olah = ["08.00", "10.30", "13.00", "15.30"]
skor_baru = ["500 ribu", "ponsel", "pulsa", "jutaan rupiah", "voucher"]
hasil_utama = []
bobot_final = []
for daftar_mhs in range(hasil_proses):
    nilai_mhs = int(rekap_temp.random() < 0.46)
    nilai_olah = rekap_temp.choice(fitur_final if nilai_mhs else jumlah_proses)
    angka_set = nilai_olah.format(ruang=rekap_temp.choice(jumlah_inti), hari=rekap_temp.choice(angka_olah),
                       jumlah_olah=rekap_temp.choice(jumlah_olah), hadiah=rekap_temp.choice(skor_baru),
                       kode=f"{rekap_temp.integers(110, 990)}", bagian=rekap_temp.choice(["metode", "hasil", "pendahuluan"]))
    if rekap_temp.random() < 0.20:
        angka_set += " " + str(rekap_temp.choice(["informasi", "segera", "terima kasih", "gratis", "kelas"]))
    bobot_final.append(angka_set)
    hasil_utama.append(nilai_mhs)
fitur_inti = pd.DataFrame({"pesan": bobot_final, "spam": hasil_utama})
kumpulan_set, kelas_final, prediksi_mhs, berkas_set = train_test_split(
    fitur_inti["pesan"], fitur_inti["spam"], test_size=0.24, random_state=311, stratify=fitur_inti["spam"]
)
uji_akhir = CountVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)
info_mhs = uji_akhir.fit_transform(kumpulan_set)
bobot_mhs = uji_akhir.transform(kelas_final)
info_set = MultinomialNB(alpha=0.65)
info_set.fit(info_mhs, prediksi_mhs)
nilai_temp = info_set.predict(bobot_mhs)
daftar_proses = info_set.predict_proba(bobot_mhs)[:, 1]
hasil_olah = ["selamat klik sekarang untuk klaim hadiah gratis", "rapat tugas kelompok di perpustakaan pukul 10.30"]
data_akhir = info_set.predict(uji_akhir.transform(hasil_olah))
print("=== DETEKSI SPAM DENGAN NAIVE BAYES ===")
print("Jumlah pesan sintetis:", len(fitur_inti))
print("Distribusi label:", fitur_inti["spam"].value_counts().sort_index().to_dict())
print("Ukuran kosakata:", len(uji_akhir.vocabulary_))
print("Akurasi pengujian:", round(accuracy_score(berkas_set, nilai_temp), 4))
print("Confusion matrix:\n", confusion_matrix(berkas_set, nilai_temp))
print("Laporan klasifikasi:\n", classification_report(berkas_set, nilai_temp, zero_division=0))
print("Rerata peluang spam:", round(float(daftar_proses.mean()), 4))
for hasil_temp, kelas_inti in zip(hasil_olah, data_akhir):
    print("Pesan:", hasil_temp)
    print("Kelas:", "SPAM" if kelas_inti == 1 else "NORMAL")
print("Jumlah fitur unigram/bigram:", info_mhs.shape[1])
assert len(nilai_temp) == len(berkas_set)
assert np.isfinite(daftar_proses).all()
print("Klasifikasi pesan selesai diproses.")

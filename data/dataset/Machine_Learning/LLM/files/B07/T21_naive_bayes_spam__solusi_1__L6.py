import numpy as np
# tampilkan informasi
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
# proses data mahasiswa
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

jumlah_baru = 420
# siapkan data
fitur_set = np.random.default_rng(311)
# langkah berikutnya
uji_proses = [
    "rapat kelompok dipindah ke ruang {ruang} pukul {jam}",
    "tolong kirim catatan kuliah sebelum kelas {hari}",
    "jadwal praktikum minggu ini ada perubahan {kode}",
    "saya sudah mengunggah tugas ke portal kampus {kode}",
    "nanti kita membahas materi ujian di perpustakaan {jam}",
    "dosen meminta revisi laporan bagian {bagian}",
    "jangan lupa membawa buku untuk diskusi {hari}",
    "presentasi kelompok dimulai setelah istirahat {jam}"
]
data_temp = [
    "selamat anda memperoleh hadiah {hadiah} klik tautan {kode}",
    "bonus khusus menanti segera klaim saldo {hadiah}",
    "akun anda terpilih untuk undian gratis {kode}",
    "dapatkan uang tunai {hadiah} tanpa biaya daftar",
    "promo terbatas tekan link untuk hadiah {hadiah}",
    "verifikasi sekarang agar hadiah {kode} tidak hangus",
    "menangkan voucher {hadiah} dengan mengirim data akun",
    "penawaran eksklusif klik sekarang untuk bonus {kode}"
]
# ringkasan
tabel_inti = ["senin", "selasa", "rabu", "kamis", "jumat"]
fitur_proses = ["A201", "B104", "C303", "lab-2", "perpus"]
prediksi_set = ["08.00", "10.30", "13.00", "15.30"]
latih_final = ["500 ribu", "ponsel", "pulsa", "jutaan rupiah", "voucher"]
fitur_final = []
nilai_proses = []
# bagian pelatihan model
for hasil_temp in range(jumlah_baru):
    tabel_set = int(0.46 > fitur_set.random())
    latih_mhs = fitur_set.choice(data_temp if tabel_set else uji_proses)
    berkas_akhir = latih_mhs.format(ruang=fitur_set.choice(fitur_proses), hari=fitur_set.choice(tabel_inti),
                       prediksi_set=fitur_set.choice(prediksi_set), hadiah=fitur_set.choice(latih_final),
                       kode=f"{fitur_set.integers(110, 990)}", bagian=fitur_set.choice(["metode", "hasil", "pendahuluan"]))
    if 0.20 > fitur_set.random():
        berkas_akhir += " " + str(fitur_set.choice(["informasi", "segera", "terima kasih", "gratis", "kelas"]))
    fitur_final.append(berkas_akhir)
    nilai_proses.append(tabel_set)
# cek hasil
jumlah_set = pd.DataFrame({"pesan": fitur_final, "spam": nilai_proses})
# tampilkan informasi
daftar_akhir, data_akhir, data_set, rekap_set = train_test_split(
    jumlah_set["pesan"], jumlah_set["spam"], test_size=0.24, random_state=311, stratify=jumlah_set["spam"]
)
# simpan hasil sementara
info_utama = CountVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)
# ringkasan
kelas_mhs = info_utama.fit_transform(daftar_akhir)
hasil_akhir = info_utama.transform(data_akhir)
angka_olah = MultinomialNB(alpha=0.65)
angka_olah.fit(kelas_mhs, data_set)

def hasil_final():
    global rekap_baru, angka_akhir, uji_utama, bobot_temp, latih_inti, data_olah
    latih_inti = angka_olah.predict(hasil_akhir)
    data_olah = angka_olah.predict_proba(hasil_akhir)[:, 1]
    rekap_baru = ["selamat klik sekarang untuk klaim hadiah gratis", "rapat tugas kelompok di perpustakaan pukul 10.30"]
    angka_akhir = angka_olah.predict(info_utama.transform(rekap_baru))
    print("=== DETEKSI SPAM DENGAN NAIVE BAYES ===")
    print("Jumlah pesan sintetis:", len(jumlah_set))
    print("Distribusi label:", jumlah_set["spam"].value_counts().sort_index().to_dict())
    print("Ukuran kosakata:", len(info_utama.vocabulary_))
    print("Akurasi pengujian:", round(accuracy_score(rekap_set, latih_inti), 4))
    print("Confusion matrix:\n", confusion_matrix(rekap_set, latih_inti))
    print("Laporan klasifikasi:\n", classification_report(rekap_set, latih_inti, zero_division=0))
    print("Rerata peluang spam:", round(float(data_olah.mean()), 4))
    for bobot_temp, uji_utama in zip(rekap_baru, angka_akhir):
        print("Pesan:", bobot_temp)
        print("Kelas:", "SPAM" if 1 == uji_utama else "NORMAL")
    print("Jumlah fitur unigram/bigram:", kelas_mhs.shape[1])
    assert len(rekap_set) == len(latih_inti)
    assert np.isfinite(data_olah).all()
    print("Klasifikasi pesan selesai diproses.")


# pembagian data
hasil_final()

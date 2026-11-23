import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

olah_20 = np.random.default_rng(311)
olah_10 = 420
olah_16 = [
    "rapat kelompok dipindah ke ruang {ruang} pukul {jam}",
    "tolong kirim catatan kuliah sebelum kelas {hari}",
    "jadwal praktikum minggu ini ada perubahan {kode}",
    "saya sudah mengunggah tugas ke portal kampus {kode}",
    "nanti kita membahas materi ujian di perpustakaan {jam}",
    "dosen meminta revisi laporan bagian {bagian}",
    "jangan lupa membawa buku untuk diskusi {hari}",
    "presentasi kelompok dimulai setelah istirahat {jam}"
]
olah_21 = [
    "selamat anda memperoleh hadiah {hadiah} klik tautan {kode}",
    "bonus khusus menanti segera klaim saldo {hadiah}",
    "akun anda terpilih untuk undian gratis {kode}",
    "dapatkan uang tunai {hadiah} tanpa biaya daftar",
    "promo terbatas tekan link untuk hadiah {hadiah}",
    "verifikasi sekarang agar hadiah {kode} tidak hangus",
    "menangkan voucher {hadiah} dengan mengirim data akun",
    "penawaran eksklusif klik sekarang untuk bonus {kode}"
]
ruang = ["A201", "B104", "C303", "lab-2", "perpus"]
hari = ["senin", "selasa", "rabu", "kamis", "jumat"]
jam = ["08.00", "10.30", "13.00", "15.30"]
hadiah = ["500 ribu", "ponsel", "pulsa", "jutaan rupiah", "voucher"]
olah_13 = []
olah_14 = []
for olah_09 in range(olah_10):
    olah_12 = int(olah_20.random() < 0.46)
    olah_17 = olah_20.choice(olah_21 if olah_12 else olah_16)
    olah_22 = olah_17.format(ruang=olah_20.choice(ruang), hari=olah_20.choice(hari),
                       jam=olah_20.choice(jam), hadiah=olah_20.choice(hadiah),
                       kode=f"{olah_20.integers(110, 990)}", bagian=olah_20.choice(["metode", "hasil", "pendahuluan"]))
    if olah_20.random() < 0.20:
        olah_22 += " " + str(olah_20.choice(["informasi", "segera", "terima kasih", "gratis", "kelas"]))
    olah_14.append(olah_22)
    olah_13.append(olah_12)
olah_05 = pd.DataFrame({"pesan": olah_14, "spam": olah_13})
olah_02, olah_01, olah_25, olah_24 = train_test_split(
    olah_05["pesan"], olah_05["spam"], test_size=0.24, random_state=311, stratify=olah_05["spam"]
)
olah_23 = CountVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)
olah_06 = olah_23.fit_transform(olah_02)
olah_07 = olah_23.transform(olah_01)
olah_15 = MultinomialNB(alpha=0.65)
olah_15.fit(olah_06, olah_25)
olah_18 = olah_15.predict(olah_07)
olah_19 = olah_15.predict_proba(olah_07)[:, 1]
olah_03 = ["selamat klik sekarang untuk klaim hadiah gratis", "rapat tugas kelompok di perpustakaan pukul 10.30"]
olah_04 = olah_15.predict(olah_23.transform(olah_03))
print("=== PEMILAH PESAN BERBASIS PROBABILITAS ===")
print("Jumlah pesan sintetis:", len(olah_05))
print("Distribusi label:", olah_05["spam"].value_counts().sort_index().to_dict())
print("Ukuran kosakata:", len(olah_23.vocabulary_))
print("Akurasi pengujian:", round(accuracy_score(olah_24, olah_18), 4))
print("Confusion matrix:\n", confusion_matrix(olah_24, olah_18))
print("Laporan klasifikasi:\n", classification_report(olah_24, olah_18, zero_division=0))
print("Rerata peluang spam:", round(float(olah_19.mean()), 4))
for olah_11, olah_08 in zip(olah_03, olah_04):
    print("Pesan:", olah_11)
    print("Kelas:", "SPAM" if olah_08 == 1 else "NORMAL")
print("Jumlah fitur unigram/bigram:", olah_06.shape[1])
assert len(olah_18) == len(olah_24)
assert np.isfinite(olah_19).all()
print("Klasifikasi pesan selesai diproses.")

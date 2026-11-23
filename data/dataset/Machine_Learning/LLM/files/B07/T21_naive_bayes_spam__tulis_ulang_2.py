import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def susun_10():
    susun_21 = np.random.default_rng(347)
    susun_11 = 510
    susun_17 = [
        "rapat kelompok dipindah ke ruang {ruang} pukul {jam}",
        "tolong kirim catatan kuliah sebelum kelas {hari}",
        "jadwal praktikum minggu ini ada perubahan {kode}",
        "saya sudah mengunggah tugas ke portal kampus {kode}",
        "nanti kita membahas materi ujian di perpustakaan {jam}",
        "dosen meminta revisi laporan bagian {bagian}",
        "jangan lupa membawa buku untuk diskusi {hari}",
        "presentasi kelompok dimulai setelah istirahat {jam}"
    ]
    susun_22 = [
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
    susun_14 = []
    susun_15 = []
    for susun_09 in range(susun_11):
        susun_13 = int(susun_21.random() < 0.46)
        susun_18 = susun_21.choice(susun_22 if susun_13 else susun_17)
        susun_23 = susun_18.format(ruang=susun_21.choice(ruang), hari=susun_21.choice(hari),
                           jam=susun_21.choice(jam), hadiah=susun_21.choice(hadiah),
                           kode=f"{susun_21.integers(110, 990)}", bagian=susun_21.choice(["metode", "hasil", "pendahuluan"]))
        if susun_21.random() < 0.20:
            susun_23 += " " + str(susun_21.choice(["informasi", "segera", "terima kasih", "gratis", "kelas"]))
        susun_15.append(susun_23)
        susun_14.append(susun_13)
    susun_05 = pd.DataFrame({"pesan": susun_15, "spam": susun_14})
    susun_02, susun_01, susun_26, susun_25 = train_test_split(
        susun_05["pesan"], susun_05["spam"], test_size=0.22, random_state=347, stratify=susun_05["spam"]
    )
    susun_24 = CountVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)
    susun_06 = susun_24.fit_transform(susun_02)
    susun_07 = susun_24.transform(susun_01)
    susun_16 = MultinomialNB(alpha=0.9)
    susun_16.fit(susun_06, susun_26)
    susun_19 = susun_16.predict(susun_07)
    susun_20 = susun_16.predict_proba(susun_07)[:, 1]
    susun_03 = ["selamat klik sekarang untuk klaim hadiah gratis", "rapat tugas kelompok di perpustakaan pukul 10.30"]
    susun_04 = susun_16.predict(susun_24.transform(susun_03))
    print("=== PEMILAH PESAN BERBASIS PROBABILITAS ===")
    print("Jumlah pesan sintetis:", len(susun_05))
    print("Distribusi label:", susun_05["spam"].value_counts().sort_index().to_dict())
    print("Ukuran kosakata:", len(susun_24.vocabulary_))
    print("Akurasi pengujian:", round(accuracy_score(susun_25, susun_19), 4))
    print("Confusion matrix:\n", confusion_matrix(susun_25, susun_19))
    print("Laporan klasifikasi:\n", classification_report(susun_25, susun_19, zero_division=0))
    print("Rerata peluang spam:", round(float(susun_20.mean()), 4))
    for susun_12, susun_08 in zip(susun_03, susun_04):
        print("Pesan:", susun_12)
        print("Kelas:", "SPAM" if susun_08 == 1 else "NORMAL")
    print("Jumlah fitur unigram/bigram:", susun_06.shape[1])
    assert len(susun_19) == len(susun_25)
    assert np.isfinite(susun_20).all()
    print("Klasifikasi pesan selesai diproses.")

if __name__ == "__main__":
    susun_10()

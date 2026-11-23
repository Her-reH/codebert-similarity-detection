import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


class EksperimenKampus:
    def jalankan(self):
        rng = np.random.default_rng(389)
        jumlah_pesan = 460
        normal = [
            "rapat kelompok dipindah ke ruang {ruang} pukul {jam}",
            "tolong kirim catatan kuliah sebelum kelas {hari}",
            "jadwal praktikum minggu ini ada perubahan {kode}",
            "saya sudah mengunggah tugas ke portal kampus {kode}",
            "nanti kita membahas materi ujian di perpustakaan {jam}",
            "dosen meminta revisi laporan bagian {bagian}",
            "jangan lupa membawa buku untuk diskusi {hari}",
            "presentasi kelompok dimulai setelah istirahat {jam}"
        ]
        spam = [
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
        labels = []
        messages = []
        for indeks in range(jumlah_pesan):
            kelas = int(rng.random() < 0.46)
            pola = rng.choice(spam if kelas else normal)
            teks = pola.format(ruang=rng.choice(ruang), hari=rng.choice(hari),
                               jam=rng.choice(jam), hadiah=rng.choice(hadiah),
                               kode=f"{rng.integers(110, 990)}", bagian=rng.choice(["metode", "hasil", "pendahuluan"]))
            if rng.random() < 0.20:
                teks += " " + str(rng.choice(["informasi", "segera", "terima kasih", "gratis", "kelas"]))
            messages.append(teks)
            labels.append(kelas)
        data = pd.DataFrame({"pesan": messages, "spam": labels})
        X_train, X_test, y_train, y_test = train_test_split(
            data["pesan"], data["spam"], test_size=0.27, random_state=389, stratify=data["spam"]
        )
        vectorizer = CountVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)
        fitur_latih = vectorizer.fit_transform(X_train)
        fitur_uji = vectorizer.transform(X_test)
        model = MultinomialNB(alpha=0.45)
        model.fit(fitur_latih, y_train)
        prediksi = model.predict(fitur_uji)
        probabilitas = model.predict_proba(fitur_uji)[:, 1]
        contoh = ["selamat klik sekarang untuk klaim hadiah gratis", "rapat tugas kelompok di perpustakaan pukul 10.30"]
        contoh_prediksi = model.predict(vectorizer.transform(contoh))
        print("=== DETEKSI SPAM DENGAN NAIVE BAYES ===")
        print("Jumlah pesan sintetis:", len(data))
        print("Distribusi label:", data["spam"].value_counts().sort_index().to_dict())
        print("Ukuran kosakata:", len(vectorizer.vocabulary_))
        print("Akurasi pengujian:", round(accuracy_score(y_test, prediksi), 4))
        print("Confusion matrix:\n", confusion_matrix(y_test, prediksi))
        print("Laporan klasifikasi:\n", classification_report(y_test, prediksi, zero_division=0))
        print("Rerata peluang spam:", round(float(probabilitas.mean()), 4))
        for kalimat, hasil in zip(contoh, contoh_prediksi):
            print("Pesan:", kalimat)
            print("Kelas:", "SPAM" if hasil == 1 else "NORMAL")
        print("Jumlah fitur unigram/bigram:", fitur_latih.shape[1])
        assert len(prediksi) == len(y_test)
        assert np.isfinite(probabilitas).all()
        print("Klasifikasi pesan selesai diproses.")

if __name__ == "__main__":
    EksperimenKampus().jalankan()

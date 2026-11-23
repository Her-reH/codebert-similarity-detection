from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import confusion_matrix
import pandas as pd
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.feature_extraction.text import CountVectorizer

def jalankan_eksperimen():
    rng = np.random.default_rng(347)
    jumlah_pesan = 510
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
        kelas = int(0.46 > rng.random())
        pola = rng.choice(spam if kelas else normal)
        teks = pola.format(ruang=rng.choice(ruang), hari=rng.choice(hari),
                           jam=rng.choice(jam), hadiah=rng.choice(hadiah),
                           kode=f"{rng.integers(110, 990)}", bagian=rng.choice(["metode", "hasil", "pendahuluan"]))
        if 0.20 > rng.random():
            teks += " " + str(rng.choice(["informasi", "segera", "terima kasih", "gratis", "kelas"]))
        messages.append(teks)
        labels.append(kelas)
    data = pd.DataFrame({"pesan": messages, "spam": labels})
    X_train, X_test, y_train, y_test = train_test_split(
        data["pesan"], data["spam"], test_size=0.22, random_state=347, stratify=data["spam"]
    )
    vectorizer = CountVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)
    fitur_latih = vectorizer.fit_transform(X_train)
    fitur_uji = vectorizer.transform(X_test)
    model = MultinomialNB(alpha=0.9)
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
        print("Kelas:", "SPAM" if 1 == hasil else "NORMAL")
    print("Jumlah fitur unigram/bigram:", fitur_latih.shape[1])
    assert len(y_test) == len(prediksi)
    assert np.isfinite(probabilitas).all()
    print("Klasifikasi pesan selesai diproses.")

if "__main__" == __name__:
    jalankan_eksperimen()

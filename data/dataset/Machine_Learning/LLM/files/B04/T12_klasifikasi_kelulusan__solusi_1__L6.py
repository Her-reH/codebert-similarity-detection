# cek hasil
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

angka_utama = np.random.default_rng(53)
info_baru = 680
# cek hasil
kumpulan_akhir = angka_utama.integers(6, 15, info_baru)
fitur_akhir = angka_utama.gamma(2.8, 1.7, info_baru)
prediksi_set = angka_utama.uniform(1, 28, info_baru)
# ringkasan
uji_proses = angka_utama.normal(71, 9.5, info_baru)
info_utama = angka_utama.normal(74, 12, info_baru)
# ringkasan
bobot_akhir = angka_utama.integers(0, 2, info_baru)
angka_baru = 0.10 * uji_proses + 0.24 * fitur_akhir - 0.30 * prediksi_set + 0.16 * info_utama - 0.55 * kumpulan_akhir + 2.2 * bobot_akhir
# ringkasan
uji_inti = 1 / (1 + np.exp(-((angka_baru - 13.0) / 5.8)))
# siapkan data
bobot_proses = angka_utama.binomial(1, uji_inti)
# pembagian data
uji_akhir = pd.DataFrame({"semester": kumpulan_akhir, "jam_belajar": fitur_akhir, "absen": prediksi_set,
                     "nilai_masuk": uji_proses, "nilai_praktik": info_utama, "organisasi": bobot_akhir,
                     "lulus": bobot_proses})
# hitung nilai
latih_temp = ["semester", "jam_belajar", "absen", "nilai_masuk", "nilai_praktik", "organisasi"]
# cek hasil
kumpulan_final = uji_akhir["lulus"]
# bagian pelatihan model
kumpulan_temp = uji_akhir[latih_temp]
info_mhs, skor_proses, kelas_mhs, data_proses = train_test_split(
    kumpulan_temp, kumpulan_final, test_size=0.24, random_state=53, stratify=kumpulan_final
)
# evaluasi hasil
angka_akhir = StandardScaler()
bobot_olah = angka_akhir.fit_transform(info_mhs)
# proses data mahasiswa
info_set = angka_akhir.transform(skor_proses)
tabel_olah = LogisticRegression(C=0.85, max_iter=1200, class_weight="balanced")
tabel_olah.fit(bobot_olah, kelas_mhs)
nilai_akhir = tabel_olah.predict(info_set)

def prediksi_temp():
    global hasil_mhs, data_mhs, angka_mhs, kumpulan_inti, rekap_final, daftar_proses
    print("=== PREDIKSI KELULUSAN MAHASISWA ===")
    rekap_final = tabel_olah.predict_proba(info_set)[:, 1]
    print("Jumlah responden sintetis:", len(uji_akhir))
    print("Distribusi kelas:", kumpulan_final.value_counts().sort_index().to_dict())
    print("Akurasi:", round(accuracy_score(data_proses, nilai_akhir), 4))
    print("Confusion matrix:\n", confusion_matrix(data_proses, nilai_akhir))
    print("Laporan klasifikasi:\n", classification_report(data_proses, nilai_akhir, zero_division=0))
    print("Rata-rata probabilitas lulus:", round(float(rekap_final.mean()), 4))
    data_mhs = pd.Series(tabel_olah.coef_[0], index=latih_temp).sort_values(key=abs, ascending=False)
    angka_mhs = pd.DataFrame([{
        "semester": 8, "jam_belajar": 12.5, "absen": 4.0,
        "nilai_masuk": 78.0, "nilai_praktik": 81.0, "organisasi": 1
    }], columns=latih_temp)
    print("Koefisien berdasarkan pengaruh absolut:\n", data_mhs.round(3).to_string())
    hasil_mhs = angka_akhir.transform(angka_mhs)
    kumpulan_inti = int(tabel_olah.predict(hasil_mhs)[0])
    daftar_proses = float(tabel_olah.predict_proba(hasil_mhs)[0, 1])
    print("Prediksi mahasiswa baru:", "LULUS" if kumpulan_inti else "BELUM LULUS")
    print("Probabilitas lulus mahasiswa baru:", round(daftar_proses, 4))
    print("Jumlah fitur yang digunakan:", len(latih_temp))
    assert set(np.unique(nilai_akhir)).issubset({0, 1})
    assert np.isfinite(rekap_final).all() and 0 <= daftar_proses <= 1
    print("Evaluasi kelulusan selesai.")
    # Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
    # Standardisasi dipelajari hanya dari bagian latih untuk menghindari kebocoran data.
    # Probabilitas kelas memberi informasi tambahan selain keputusan biner.
    # Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
    # Standardisasi dipelajari hanya dari bagian latih untuk menghindari kebocoran data.
    # Probabilitas kelas memberi informasi tambahan selain keputusan biner.


prediksi_temp()

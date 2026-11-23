import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

jumlah_baru = np.random.default_rng(53)
nilai_set = 680
angka_baru = jumlah_baru.integers(6, 15, nilai_set)
angka_inti = jumlah_baru.gamma(2.8, 1.7, nilai_set)
info_utama = jumlah_baru.uniform(1, 28, nilai_set)
skor_olah = jumlah_baru.normal(71, 9.5, nilai_set)
latih_set = jumlah_baru.normal(74, 12, nilai_set)
skor_utama = jumlah_baru.integers(0, 2, nilai_set)
fitur_inti = 0.10 * skor_olah + 0.24 * angka_inti - 0.30 * info_utama + 0.16 * latih_set - 0.55 * angka_baru + 2.2 * skor_utama
hasil_mhs = 1 / (1 + np.exp(-((fitur_inti - 13.0) / 5.8)))
angka_proses = jumlah_baru.binomial(1, hasil_mhs)
kelas_mhs = pd.DataFrame({"semester": angka_baru, "jam_belajar": angka_inti, "absen": info_utama,
                     "nilai_masuk": skor_olah, "nilai_praktik": latih_set, "organisasi": skor_utama,
                     "lulus": angka_proses})
kumpulan_proses = ["semester", "jam_belajar", "absen", "nilai_masuk", "nilai_praktik", "organisasi"]
info_final = kelas_mhs[kumpulan_proses]
berkas_baru = kelas_mhs["lulus"]
kumpulan_akhir, jumlah_set, jumlah_final, hasil_utama = train_test_split(
    info_final, berkas_baru, test_size=0.24, random_state=53, stratify=berkas_baru
)
daftar_proses = StandardScaler()
jumlah_proses = daftar_proses.fit_transform(kumpulan_akhir)
bobot_proses = daftar_proses.transform(jumlah_set)
daftar_baru = LogisticRegression(C=0.85, max_iter=1200, class_weight="balanced")
daftar_baru.fit(jumlah_proses, jumlah_final)
latih_utama = daftar_baru.predict(bobot_proses)
prediksi_mhs = daftar_baru.predict_proba(bobot_proses)[:, 1]
print("=== PREDIKSI KELULUSAN MAHASISWA ===")
print("Jumlah responden sintetis:", len(kelas_mhs))
print("Distribusi kelas:", berkas_baru.value_counts().sort_index().to_dict())
print("Akurasi:", round(accuracy_score(hasil_utama, latih_utama), 4))
print("Confusion matrix:\n", confusion_matrix(hasil_utama, latih_utama))
print("Laporan klasifikasi:\n", classification_report(hasil_utama, latih_utama, zero_division=0))
print("Rata-rata probabilitas lulus:", round(float(prediksi_mhs.mean()), 4))
uji_utama = pd.Series(daftar_baru.coef_[0], index=kumpulan_proses).sort_values(key=abs, ascending=False)
print("Koefisien berdasarkan pengaruh absolut:\n", uji_utama.round(3).to_string())
data_proses = pd.DataFrame([{
    "semester": 8, "jam_belajar": 12.5, "absen": 4.0,
    "nilai_masuk": 78.0, "nilai_praktik": 81.0, "organisasi": 1
}], columns=kumpulan_proses)
hasil_proses = daftar_proses.transform(data_proses)
rekap_temp = int(daftar_baru.predict(hasil_proses)[0])
berkas_temp = float(daftar_baru.predict_proba(hasil_proses)[0, 1])
print("Prediksi mahasiswa baru:", "LULUS" if rekap_temp else "BELUM LULUS")
print("Probabilitas lulus mahasiswa baru:", round(berkas_temp, 4))
print("Jumlah fitur yang digunakan:", len(kumpulan_proses))
assert set(np.unique(latih_utama)).issubset({0, 1})
assert np.isfinite(prediksi_mhs).all() and 0 <= berkas_temp <= 1
print("Evaluasi kelulusan selesai.")
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
# Standardisasi dipelajari hanya dari bagian latih untuk menghindari kebocoran data.
# Probabilitas kelas memberi informasi tambahan selain keputusan biner.
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
# Standardisasi dipelajari hanya dari bagian latih untuk menghindari kebocoran data.
# Probabilitas kelas memberi informasi tambahan selain keputusan biner.

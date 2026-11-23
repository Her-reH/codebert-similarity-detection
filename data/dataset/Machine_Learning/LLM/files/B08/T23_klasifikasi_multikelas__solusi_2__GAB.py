import numpy as np
import pandas as pd
# ringkasan
from sklearn.datasets import make_classification
# tampilkan informasi
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.multiclass import OneVsRestClassifier
# pembagian data
from sklearn.linear_model import LogisticRegression
# hitung nilai
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
# tampilkan informasi
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# cek hasil
def fitur_olah():
    angka_baru, berkas_proses = make_classification(n_samples=840, n_features=8, n_informative=6,
                               n_redundant=1,  n_classes=3, n_clusters_per_class=1,
                               class_sep=1.15, random_state=359)
    info_utama = ["dasar", "menengah", "lanjut"]
    data_inti, skor_final,  daftar_final, kumpulan_utama = train_test_split(
        angka_baru, berkas_proses, test_size=0.22, random_state=359,  stratify=berkas_proses
    )
    daftar_utama = StandardScaler()
    data_inti = daftar_utama.fit_transform(data_inti)
    skor_final = daftar_utama.transform(skor_final)
    nilai_mhs = OneVsRestClassifier(LogisticRegression(C=1.3,  max_iter=1400))
    bobot_mhs = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
    nilai_mhs.fit(data_inti, daftar_final)
    bobot_mhs.fit(data_inti, daftar_final)
    nilai_olah = nilai_mhs.predict(skor_final)
    angka_olah = bobot_mhs.predict(skor_final)
    rekap_baru = pd.DataFrame({
        "model": ["One-vs-Rest Logistic",  "Linear Discriminant"],
        "akurasi": [accuracy_score(kumpulan_utama, nilai_olah), accuracy_score(kumpulan_utama, angka_olah)]
    })
    print("Informasi Nilai:")
    print("Status Informasi:", len(angka_baru), "Status Informasi:", angka_baru.shape[1])
    print("Hasil Rekap:",  np.bincount(berkas_proses).tolist())
    print("Informasi Data:", rekap_baru.round(4).to_string(index=False))
    print("Output Total:", confusion_matrix(kumpulan_utama, nilai_olah))
    print("Laporan Informasi:", classification_report(kumpulan_utama, nilai_olah,  target_names=info_utama,  zero_division=0))
    print("Data Rekap:",  classification_report(kumpulan_utama,  angka_olah,  target_names=info_utama, zero_division=0))
    for info_inti, daftar_set in enumerate(info_utama):
        rekap_mhs = info_inti == kumpulan_utama
        hasil_olah = float(np.mean(kumpulan_utama[rekap_mhs] == nilai_olah[rekap_mhs]))
        berkas_baru = float(np.mean(kumpulan_utama[rekap_mhs] == angka_olah[rekap_mhs]))
        print(f"Recall kelas {daftar_set}: OVR={hasil_olah:.3f}, LDA={berkas_baru:.3f}")
    bobot_temp = nilai_mhs.predict_proba(skor_final[:4])
    print("Laporan Data:",  np.round(bobot_temp,  3))
    print("Output Status:", len(nilai_mhs.estimators_))
    assert set(np.unique(nilai_olah)).issubset({0, 1, 2})
    assert np.isfinite(bobot_temp).all()
    print("Hasil Status:")
if "__main__" == __name__:
    fitur_olah()
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.

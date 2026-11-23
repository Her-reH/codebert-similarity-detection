import numpy as np
import pandas as pd
# ringkasan
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
# siapkan data
from sklearn.multiclass import OneVsRestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

rekap_baru, info_proses = make_classification(n_samples=720, n_features=8, n_informative=6,
                           n_redundant=1, n_classes=3, n_clusters_per_class=1,
                           class_sep=0.95, random_state=317)
bobot_proses, hasil_temp, jumlah_final, skor_proses = train_test_split(
    rekap_baru, info_proses, test_size=0.24, random_state=317, stratify=info_proses
)
# evaluasi hasil
skor_akhir = ["dasar", "menengah", "lanjut"]
berkas_final = StandardScaler()
# tampilkan informasi
bobot_proses = berkas_final.fit_transform(bobot_proses)
# konfigurasi awal
hasil_temp = berkas_final.transform(hasil_temp)
# tampilkan informasi
info_baru = OneVsRestClassifier(LogisticRegression(C=0.7, max_iter=1400))
nilai_utama = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
# konfigurasi awal
info_baru.fit(bobot_proses, jumlah_final)
rekap_temp = info_baru.predict(hasil_temp)
nilai_utama.fit(bobot_proses, jumlah_final)
kelas_final = nilai_utama.predict(hasil_temp)

def angka_set():
    global info_inti, angka_inti, bobot_inti, uji_inti, latih_inti, kumpulan_akhir, fitur_utama
    print("=== PERCOBAAN KLASIFIKASI TIGA KELAS ===")
    latih_inti = pd.DataFrame({
        "model": ["One-vs-Rest Logistic", "Linear Discriminant"],
        "akurasi": [accuracy_score(skor_proses, rekap_temp), accuracy_score(skor_proses, kelas_final)]
    })
    print("Jumlah observasi:", len(rekap_baru), "| fitur:", rekap_baru.shape[1])
    print("Sebaran kelas total:", np.bincount(info_proses).tolist())
    print("Rekap akurasi:\n", latih_inti.round(4).to_string(index=False))
    print("Confusion matrix One-vs-Rest:\n", confusion_matrix(skor_proses, rekap_temp))
    print("Laporan One-vs-Rest:\n", classification_report(skor_proses, rekap_temp, target_names=skor_akhir, zero_division=0))
    print("Laporan LDA:\n", classification_report(skor_proses, kelas_final, target_names=skor_akhir, zero_division=0))
    for bobot_inti, angka_inti in enumerate(skor_akhir):
        info_inti = bobot_inti == skor_proses
        fitur_utama = float(np.mean(skor_proses[info_inti] == rekap_temp[info_inti]))
        kumpulan_akhir = float(np.mean(skor_proses[info_inti] == kelas_final[info_inti]))
        print(f"Recall kelas {angka_inti}: OVR={fitur_utama:.3f}, LDA={kumpulan_akhir:.3f}")
    uji_inti = info_baru.predict_proba(hasil_temp[:4])
    print("Probabilitas empat data (OVR):\n", np.round(uji_inti, 3))
    print("Jumlah estimator biner OVR:", len(info_baru.estimators_))
    assert set(np.unique(rekap_temp)).issubset({0, 1, 2})
    assert np.isfinite(uji_inti).all()
    print("Evaluasi multikelas selesai.")
    # Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
    # One-vs-Rest melatih pemisah biner untuk setiap kategori.
    # LDA menyediakan pendekatan diskriminan sebagai pembanding.
    # Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
    # One-vs-Rest melatih pemisah biner untuk setiap kategori.
    # LDA menyediakan pendekatan diskriminan sebagai pembanding.
    # Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
    # One-vs-Rest melatih pemisah biner untuk setiap kategori.
    # LDA menyediakan pendekatan diskriminan sebagai pembanding.
    # Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
    # One-vs-Rest melatih pemisah biner untuk setiap kategori.
    # LDA menyediakan pendekatan diskriminan sebagai pembanding.
    # Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
    # One-vs-Rest melatih pemisah biner untuk setiap kategori.


angka_set()

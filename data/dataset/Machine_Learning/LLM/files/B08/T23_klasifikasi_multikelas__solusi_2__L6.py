import numpy as np
import pandas as pd
# simpan hasil sementara
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
# pembagian data
from sklearn.multiclass import OneVsRestClassifier
# evaluasi hasil
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def berkas_mhs():
    nilai_inti, nilai_utama = make_classification(n_samples=840, n_features=8, n_informative=6,
                               n_redundant=1, n_classes=3, n_clusters_per_class=1,
                               class_sep=1.15, random_state=359)
    angka_proses = ["dasar", "menengah", "lanjut"]
    angka_olah, fitur_temp, info_set, angka_mhs = train_test_split(
        nilai_inti, nilai_utama, test_size=0.22, random_state=359, stratify=nilai_utama
    )
    fitur_baru = StandardScaler()
    angka_olah = fitur_baru.fit_transform(angka_olah)
    fitur_temp = fitur_baru.transform(fitur_temp)
    skor_akhir = OneVsRestClassifier(LogisticRegression(C=1.3, max_iter=1400))
    nilai_baru = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
    skor_akhir.fit(angka_olah, info_set)
    nilai_baru.fit(angka_olah, info_set)
    hasil_temp = skor_akhir.predict(fitur_temp)
    rekap_baru = nilai_baru.predict(fitur_temp)
    hasil_akhir = pd.DataFrame({
        "model": ["One-vs-Rest Logistic", "Linear Discriminant"],
        "akurasi": [accuracy_score(angka_mhs, hasil_temp), accuracy_score(angka_mhs, rekap_baru)]
    })
    print("=== PERCOBAAN KLASIFIKASI TIGA KELAS ===")
    print("Jumlah observasi:", len(nilai_inti), "| fitur:", nilai_inti.shape[1])
    print("Sebaran kelas total:", np.bincount(nilai_utama).tolist())
    print("Rekap akurasi:\n", hasil_akhir.round(4).to_string(index=False))
    print("Confusion matrix One-vs-Rest:\n", confusion_matrix(angka_mhs, hasil_temp))
    print("Laporan One-vs-Rest:\n", classification_report(angka_mhs, hasil_temp, target_names=angka_proses, zero_division=0))
    print("Laporan LDA:\n", classification_report(angka_mhs, rekap_baru, target_names=angka_proses, zero_division=0))
    for angka_final, bobot_proses in enumerate(angka_proses):
        data_mhs = angka_final == angka_mhs
        info_temp = float(np.mean(angka_mhs[data_mhs] == hasil_temp[data_mhs]))
        info_mhs = float(np.mean(angka_mhs[data_mhs] == rekap_baru[data_mhs]))
        print(f"Recall kelas {bobot_proses}: OVR={info_temp:.3f}, LDA={info_mhs:.3f}")
    uji_final = skor_akhir.predict_proba(fitur_temp[:4])
    print("Probabilitas empat data (OVR):\n", np.round(uji_final, 3))
    print("Jumlah estimator biner OVR:", len(skor_akhir.estimators_))
    assert set(np.unique(hasil_temp)).issubset({0, 1, 2})
    assert np.isfinite(uji_final).all()
    print("Evaluasi multikelas selesai.")

# ringkasan
if "__main__" == __name__:
    berkas_mhs()
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.

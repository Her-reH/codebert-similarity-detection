import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.multiclass import OneVsRestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

fitur_utama, data_proses = make_classification(n_samples=720, n_features=8, n_informative=6,
                           n_redundant=1, n_classes=3, n_clusters_per_class=1,
                           class_sep=0.95, random_state=317)
skor_proses = ["dasar", "menengah", "lanjut"]
berkas_utama, info_olah, fitur_proses, uji_set = train_test_split(
    fitur_utama, data_proses, test_size=0.24, random_state=317, stratify=data_proses
)
daftar_olah = StandardScaler()
berkas_utama = daftar_olah.fit_transform(berkas_utama)
info_olah = daftar_olah.transform(info_olah)
fitur_mhs = OneVsRestClassifier(LogisticRegression(C=0.7, max_iter=1400))
kumpulan_inti = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
fitur_mhs.fit(berkas_utama, fitur_proses)
kumpulan_inti.fit(berkas_utama, fitur_proses)
rekap_mhs = fitur_mhs.predict(info_olah)
nilai_set = kumpulan_inti.predict(info_olah)
uji_olah = pd.DataFrame({
    "model": ["One-vs-Rest Logistic", "Linear Discriminant"],
    "akurasi": [accuracy_score(uji_set, rekap_mhs), accuracy_score(uji_set, nilai_set)]
})
print("=== PERCOBAAN KLASIFIKASI TIGA KELAS ===")
print("Jumlah observasi:", len(fitur_utama), "| fitur:", fitur_utama.shape[1])
print("Sebaran kelas total:", np.bincount(data_proses).tolist())
print("Rekap akurasi:\n", uji_olah.round(4).to_string(index=False))
print("Confusion matrix One-vs-Rest:\n", confusion_matrix(uji_set, rekap_mhs))
print("Laporan One-vs-Rest:\n", classification_report(uji_set, rekap_mhs, target_names=skor_proses, zero_division=0))
print("Laporan LDA:\n", classification_report(uji_set, nilai_set, target_names=skor_proses, zero_division=0))
for kumpulan_baru, info_set in enumerate(skor_proses):
    uji_proses = uji_set == kumpulan_baru
    daftar_temp = float(np.mean(rekap_mhs[uji_proses] == uji_set[uji_proses]))
    tabel_set = float(np.mean(nilai_set[uji_proses] == uji_set[uji_proses]))
    print(f"Recall kelas {info_set}: OVR={daftar_temp:.3f}, LDA={tabel_set:.3f}")
skor_mhs = fitur_mhs.predict_proba(info_olah[:4])
print("Probabilitas empat data (OVR):\n", np.round(skor_mhs, 3))
print("Jumlah estimator biner OVR:", len(fitur_mhs.estimators_))
assert set(np.unique(rekap_mhs)).issubset({0, 1, 2})
assert np.isfinite(skor_mhs).all()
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

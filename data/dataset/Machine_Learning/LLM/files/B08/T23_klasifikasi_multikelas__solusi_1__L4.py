from sklearn.metrics import confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import make_classification
from sklearn.multiclass import OneVsRestClassifier
import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
import pandas as pd

X, y = make_classification(n_samples=720, n_features=8, n_informative=6,
                           n_redundant=1, n_classes=3, n_clusters_per_class=1,
                           class_sep=0.95, random_state=317)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.24, random_state=317, stratify=y
)
nama_kelas = ["dasar", "menengah", "lanjut"]
penyekala = StandardScaler()
X_train = penyekala.fit_transform(X_train)
model_ovr = OneVsRestClassifier(LogisticRegression(C=0.7, max_iter=1400))
X_test = penyekala.transform(X_test)
model_lda = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
model_ovr.fit(X_train, y_train)
tebakan_ovr = model_ovr.predict(X_test)
model_lda.fit(X_train, y_train)
tebakan_lda = model_lda.predict(X_test)
ringkasan = pd.DataFrame({
    "model": ["One-vs-Rest Logistic", "Linear Discriminant"],
    "akurasi": [accuracy_score(y_test, tebakan_ovr), accuracy_score(y_test, tebakan_lda)]
})
print("=== PERCOBAAN KLASIFIKASI TIGA KELAS ===")
print("Jumlah observasi:", len(X), "| fitur:", X.shape[1])
print("Sebaran kelas total:", np.bincount(y).tolist())
print("Rekap akurasi:\n", ringkasan.round(4).to_string(index=False))
print("Confusion matrix One-vs-Rest:\n", confusion_matrix(y_test, tebakan_ovr))
print("Laporan One-vs-Rest:\n", classification_report(y_test, tebakan_ovr, target_names=nama_kelas, zero_division=0))
print("Laporan LDA:\n", classification_report(y_test, tebakan_lda, target_names=nama_kelas, zero_division=0))
for nomor, nama in enumerate(nama_kelas):
    bagian = nomor == y_test
    tepat_ovr = float(np.mean(y_test[bagian] == tebakan_ovr[bagian]))
    tepat_lda = float(np.mean(y_test[bagian] == tebakan_lda[bagian]))
    print(f"Recall kelas {nama}: OVR={tepat_ovr:.3f}, LDA={tepat_lda:.3f}")
probabilitas = model_ovr.predict_proba(X_test[:4])
print("Probabilitas empat data (OVR):\n", np.round(probabilitas, 3))
print("Jumlah estimator biner OVR:", len(model_ovr.estimators_))
assert set(np.unique(tebakan_ovr)).issubset({0, 1, 2})
assert np.isfinite(probabilitas).all()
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

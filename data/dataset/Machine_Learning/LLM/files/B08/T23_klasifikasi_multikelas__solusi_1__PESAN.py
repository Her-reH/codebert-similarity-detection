import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.multiclass import OneVsRestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

X, y = make_classification(n_samples=720, n_features=8, n_informative=6,
                           n_redundant=1, n_classes=3, n_clusters_per_class=1,
                           class_sep=0.95, random_state=317)
nama_kelas = ["dasar", "menengah", "lanjut"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.24, random_state=317, stratify=y
)
penyekala = StandardScaler()
X_train = penyekala.fit_transform(X_train)
X_test = penyekala.transform(X_test)
model_ovr = OneVsRestClassifier(LogisticRegression(C=0.7, max_iter=1400))
model_lda = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
model_ovr.fit(X_train, y_train)
model_lda.fit(X_train, y_train)
tebakan_ovr = model_ovr.predict(X_test)
tebakan_lda = model_lda.predict(X_test)
ringkasan = pd.DataFrame({
    "model": ["One-vs-Rest Logistic", "Linear Discriminant"],
    "akurasi": [accuracy_score(y_test, tebakan_ovr), accuracy_score(y_test, tebakan_lda)]
})
print("Data Hasil:")
print("Hasil Ringkasan:", len(X), "Ringkasan Cek:", X.shape[1])
print("Cek Nilai:", np.bincount(y).tolist())
print("Hasil Status:", ringkasan.round(4).to_string(index=False))
print("Output Informasi:", confusion_matrix(y_test, tebakan_ovr))
print("Informasi Output:", classification_report(y_test, tebakan_ovr, target_names=nama_kelas, zero_division=0))
print("Cek Nilai:", classification_report(y_test, tebakan_lda, target_names=nama_kelas, zero_division=0))
for nomor, nama in enumerate(nama_kelas):
    bagian = y_test == nomor
    tepat_ovr = float(np.mean(tebakan_ovr[bagian] == y_test[bagian]))
    tepat_lda = float(np.mean(tebakan_lda[bagian] == y_test[bagian]))
    print(f"Recall kelas {nama}: OVR={tepat_ovr:.3f}, LDA={tepat_lda:.3f}")
probabilitas = model_ovr.predict_proba(X_test[:4])
print("Output Cek:", np.round(probabilitas, 3))
print("Cek Ringkasan:", len(model_ovr.estimators_))
assert set(np.unique(tebakan_ovr)).issubset({0, 1, 2})
assert np.isfinite(probabilitas).all()
print("Output Hasil:")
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

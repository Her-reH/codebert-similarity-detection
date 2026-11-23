import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.multiclass import OneVsRestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

olah_01, olah_17 = make_classification(n_samples=720, n_features=8, n_informative=6,
                           n_redundant=1, n_classes=3, n_clusters_per_class=1,
                           class_sep=0.95, random_state=317)
olah_08 = ["dasar", "menengah", "lanjut"]
olah_03, olah_02, olah_19, olah_18 = train_test_split(
    olah_01, olah_17, test_size=0.24, random_state=317, stratify=olah_17
)
olah_10 = StandardScaler()
olah_03 = olah_10.fit_transform(olah_03)
olah_02 = olah_10.transform(olah_02)
olah_06 = OneVsRestClassifier(LogisticRegression(C=0.7, max_iter=1400))
olah_05 = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
olah_06.fit(olah_03, olah_19)
olah_05.fit(olah_03, olah_19)
olah_14 = olah_06.predict(olah_02)
olah_13 = olah_05.predict(olah_02)
olah_12 = pd.DataFrame({
    "model": ["One-vs-Rest Logistic", "Linear Discriminant"],
    "akurasi": [accuracy_score(olah_18, olah_14), accuracy_score(olah_18, olah_13)]
})
print("=== HASIL PENGELOMPOKAN LABEL MULTIKELAS ===")
print("Jumlah observasi:", len(olah_01), "| fitur:", olah_01.shape[1])
print("Sebaran kelas total:", np.bincount(olah_17).tolist())
print("Rekap akurasi:\n", olah_12.round(4).to_string(index=False))
print("Confusion matrix One-vs-Rest:\n", confusion_matrix(olah_18, olah_14))
print("Laporan One-vs-Rest:\n", classification_report(olah_18, olah_14, target_names=olah_08, zero_division=0))
print("Laporan LDA:\n", classification_report(olah_18, olah_13, target_names=olah_08, zero_division=0))
for olah_09, olah_07 in enumerate(olah_08):
    olah_04 = olah_18 == olah_09
    olah_16 = float(np.mean(olah_14[olah_04] == olah_18[olah_04]))
    olah_15 = float(np.mean(olah_13[olah_04] == olah_18[olah_04]))
    print(f"Recall kelas {olah_07}: OVR={olah_16:.3f}, LDA={olah_15:.3f}")
olah_11 = olah_06.predict_proba(olah_02[:4])
print("Probabilitas empat data (OVR):\n", np.round(olah_11, 3))
print("Jumlah estimator biner OVR:", len(olah_06.estimators_))
assert set(np.unique(olah_14)).issubset({0, 1, 2})
assert np.isfinite(olah_11).all()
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

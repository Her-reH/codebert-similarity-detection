import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.multiclass import OneVsRestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def susun_05():
    susun_01, susun_18 = make_classification(n_samples=840, n_features=8, n_informative=6,
                               n_redundant=1, n_classes=3, n_clusters_per_class=1,
                               class_sep=1.15, random_state=359)
    susun_09 = ["dasar", "menengah", "lanjut"]
    susun_03, susun_02, susun_20, susun_19 = train_test_split(
        susun_01, susun_18, test_size=0.22, random_state=359, stratify=susun_18
    )
    susun_11 = StandardScaler()
    susun_03 = susun_11.fit_transform(susun_03)
    susun_02 = susun_11.transform(susun_02)
    susun_07 = OneVsRestClassifier(LogisticRegression(C=1.3, max_iter=1400))
    susun_06 = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
    susun_07.fit(susun_03, susun_20)
    susun_06.fit(susun_03, susun_20)
    susun_15 = susun_07.predict(susun_02)
    susun_14 = susun_06.predict(susun_02)
    susun_13 = pd.DataFrame({
        "model": ["One-vs-Rest Logistic", "Linear Discriminant"],
        "akurasi": [accuracy_score(susun_19, susun_15), accuracy_score(susun_19, susun_14)]
    })
    print("=== HASIL PENGELOMPOKAN LABEL MULTIKELAS ===")
    print("Jumlah observasi:", len(susun_01), "| fitur:", susun_01.shape[1])
    print("Sebaran kelas total:", np.bincount(susun_18).tolist())
    print("Rekap akurasi:\n", susun_13.round(4).to_string(index=False))
    print("Confusion matrix One-vs-Rest:\n", confusion_matrix(susun_19, susun_15))
    print("Laporan One-vs-Rest:\n", classification_report(susun_19, susun_15, target_names=susun_09, zero_division=0))
    print("Laporan LDA:\n", classification_report(susun_19, susun_14, target_names=susun_09, zero_division=0))
    for susun_10, susun_08 in enumerate(susun_09):
        susun_04 = susun_19 == susun_10
        susun_17 = float(np.mean(susun_15[susun_04] == susun_19[susun_04]))
        susun_16 = float(np.mean(susun_14[susun_04] == susun_19[susun_04]))
        print(f"Recall kelas {susun_08}: OVR={susun_17:.3f}, LDA={susun_16:.3f}")
    susun_12 = susun_07.predict_proba(susun_02[:4])
    print("Probabilitas empat data (OVR):\n", np.round(susun_12, 3))
    print("Jumlah estimator biner OVR:", len(susun_07.estimators_))
    assert set(np.unique(susun_15)).issubset({0, 1, 2})
    assert np.isfinite(susun_12).all()
    print("Evaluasi multikelas selesai.")

if __name__ == "__main__":
    susun_05()
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.

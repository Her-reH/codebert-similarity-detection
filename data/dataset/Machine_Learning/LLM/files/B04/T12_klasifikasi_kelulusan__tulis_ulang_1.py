import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

olah_24 = np.random.default_rng(53)
olah_11 = 680
olah_26 = olah_24.integers(6, 15, olah_11)
olah_10 = olah_24.gamma(2.8, 1.7, olah_11)
olah_06 = olah_24.uniform(1, 28, olah_11)
olah_17 = olah_24.normal(71, 9.5, olah_11)
olah_20 = olah_24.normal(74, 12, olah_11)
olah_18 = olah_24.integers(0, 2, olah_11)
olah_27 = 0.10 * olah_17 + 0.24 * olah_10 - 0.30 * olah_06 + 0.16 * olah_20 - 0.55 * olah_26 + 2.2 * olah_18
olah_19 = 1 / (1 + np.exp(-((olah_27 - 13.0) / 5.8)))
olah_15 = olah_24.binomial(1, olah_19)
olah_08 = pd.DataFrame({"semester": olah_26, "jam_belajar": olah_10, "absen": olah_06,
                     "nilai_masuk": olah_17, "nilai_praktik": olah_20, "organisasi": olah_18,
                     "lulus": olah_15})
olah_14 = ["semester", "jam_belajar", "absen", "nilai_masuk", "nilai_praktik", "organisasi"]
olah_01 = olah_08[olah_14]
olah_28 = olah_08["lulus"]
olah_04, olah_02, olah_30, olah_29 = train_test_split(
    olah_01, olah_28, test_size=0.24, random_state=53, stratify=olah_28
)
olah_25 = StandardScaler()
olah_05 = olah_25.fit_transform(olah_04)
olah_03 = olah_25.transform(olah_02)
olah_12 = LogisticRegression(C=0.85, max_iter=1200, class_weight="balanced")
olah_12.fit(olah_05, olah_30)
olah_09 = olah_12.predict(olah_03)
olah_22 = olah_12.predict_proba(olah_03)[:, 1]
print("=== HASIL KLASIFIKASI KELULUSAN ===")
print("Jumlah responden sintetis:", len(olah_08))
print("Distribusi kelas:", olah_28.value_counts().sort_index().to_dict())
print("Akurasi:", round(accuracy_score(olah_29, olah_09), 4))
print("Confusion matrix:\n", confusion_matrix(olah_29, olah_09))
print("Laporan klasifikasi:\n", classification_report(olah_29, olah_09, zero_division=0))
print("Rata-rata probabilitas lulus:", round(float(olah_22.mean()), 4))
olah_13 = pd.Series(olah_12.coef_[0], index=olah_14).sort_values(key=abs, ascending=False)
print("Koefisien berdasarkan pengaruh absolut:\n", olah_13.round(3).to_string())
olah_16 = pd.DataFrame([{
    "semester": 8, "jam_belajar": 12.5, "absen": 4.0,
    "nilai_masuk": 78.0, "nilai_praktik": 81.0, "organisasi": 1
}], columns=olah_14)
olah_07 = olah_25.transform(olah_16)
olah_21 = int(olah_12.predict(olah_07)[0])
olah_23 = float(olah_12.predict_proba(olah_07)[0, 1])
print("Prediksi mahasiswa baru:", "LULUS" if olah_21 else "BELUM LULUS")
print("Probabilitas lulus mahasiswa baru:", round(olah_23, 4))
print("Jumlah fitur yang digunakan:", len(olah_14))
assert set(np.unique(olah_09)).issubset({0, 1})
assert np.isfinite(olah_22).all() and 0 <= olah_23 <= 1
print("Evaluasi kelulusan selesai.")
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
# Standardisasi dipelajari hanya dari bagian latih untuk menghindari kebocoran data.
# Probabilitas kelas memberi informasi tambahan selain keputusan biner.
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
# Standardisasi dipelajari hanya dari bagian latih untuk menghindari kebocoran data.
# Probabilitas kelas memberi informasi tambahan selain keputusan biner.

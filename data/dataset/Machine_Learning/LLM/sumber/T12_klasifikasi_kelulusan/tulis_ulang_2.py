import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def susun_10():
    susun_25 = np.random.default_rng(89)
    susun_12 = 760
    susun_27 = susun_25.integers(6, 15, susun_12)
    susun_11 = susun_25.gamma(2.8, 2.1, susun_12)
    susun_06 = susun_25.uniform(1, 28, susun_12)
    susun_18 = susun_25.normal(71, 11.0, susun_12)
    susun_21 = susun_25.normal(74, 12, susun_12)
    susun_19 = susun_25.integers(0, 2, susun_12)
    susun_28 = 0.10 * susun_18 + 0.24 * susun_11 - 0.30 * susun_06 + 0.16 * susun_21 - 0.55 * susun_27 + 2.2 * susun_19
    susun_20 = 1 / (1 + np.exp(-((susun_28 - 12.0) / 5.8)))
    susun_16 = susun_25.binomial(1, susun_20)
    susun_08 = pd.DataFrame({"semester": susun_27, "jam_belajar": susun_11, "absen": susun_06,
                         "nilai_masuk": susun_18, "nilai_praktik": susun_21, "organisasi": susun_19,
                         "lulus": susun_16})
    susun_15 = ["semester", "jam_belajar", "absen", "nilai_masuk", "nilai_praktik", "organisasi"]
    susun_01 = susun_08[susun_15]
    susun_29 = susun_08["lulus"]
    susun_04, susun_02, susun_31, susun_30 = train_test_split(
        susun_01, susun_29, test_size=0.22, random_state=89, stratify=susun_29
    )
    susun_26 = StandardScaler()
    susun_05 = susun_26.fit_transform(susun_04)
    susun_03 = susun_26.transform(susun_02)
    susun_13 = LogisticRegression(C=1.2, max_iter=1200, class_weight="balanced")
    susun_13.fit(susun_05, susun_31)
    susun_09 = susun_13.predict(susun_03)
    susun_23 = susun_13.predict_proba(susun_03)[:, 1]
    print("=== HASIL KLASIFIKASI KELULUSAN ===")
    print("Jumlah responden sintetis:", len(susun_08))
    print("Distribusi kelas:", susun_29.value_counts().sort_index().to_dict())
    print("Akurasi:", round(accuracy_score(susun_30, susun_09), 4))
    print("Confusion matrix:\n", confusion_matrix(susun_30, susun_09))
    print("Laporan klasifikasi:\n", classification_report(susun_30, susun_09, zero_division=0))
    print("Rata-rata probabilitas lulus:", round(float(susun_23.mean()), 4))
    susun_14 = pd.Series(susun_13.coef_[0], index=susun_15).sort_values(key=abs, ascending=False)
    print("Koefisien berdasarkan pengaruh absolut:\n", susun_14.round(3).to_string())
    susun_17 = pd.DataFrame([{
        "semester": 8, "jam_belajar": 12.5, "absen": 4.0,
        "nilai_masuk": 78.0, "nilai_praktik": 81.0, "organisasi": 1
    }], columns=susun_15)
    susun_07 = susun_26.transform(susun_17)
    susun_22 = int(susun_13.predict(susun_07)[0])
    susun_24 = float(susun_13.predict_proba(susun_07)[0, 1])
    print("Prediksi mahasiswa baru:", "LULUS" if susun_22 else "BELUM LULUS")
    print("Probabilitas lulus mahasiswa baru:", round(susun_24, 4))
    print("Jumlah fitur yang digunakan:", len(susun_15))
    assert set(np.unique(susun_09)).issubset({0, 1})
    assert np.isfinite(susun_23).all() and 0 <= susun_24 <= 1
    print("Evaluasi kelulusan selesai.")

if __name__ == "__main__":
    susun_10()
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.

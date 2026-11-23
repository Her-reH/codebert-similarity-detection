import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def susun_07():
    susun_01, susun_13 = make_classification(n_samples=860, n_features=7, n_informative=4,
                               n_redundant=1, class_sep=1.15, random_state=113)
    susun_08 = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
    susun_03, susun_02, susun_15, susun_14 = train_test_split(
        susun_01, susun_13, test_size=0.22, stratify=susun_13, random_state=113
    )
    susun_10 = DecisionTreeClassifier(criterion="gini", max_depth=5,
                                   min_samples_leaf=4, random_state=113)
    susun_10.fit(susun_03, susun_15)
    susun_11 = susun_10.predict(susun_02)
    susun_12 = susun_10.predict_proba(susun_02)[:, 1]
    susun_04 = accuracy_score(susun_14, susun_11)
    print("=== HASIL POHON KLASIFIKASI ===")
    print("Jumlah sampel:", len(susun_01), "| fitur:", susun_01.shape[1])
    print("Kedalaman pohon aktual:", susun_10.get_depth())
    print("Jumlah daun:", susun_10.get_n_leaves())
    print("Akurasi pengujian:", round(susun_04, 4))
    print("Confusion matrix:\n", confusion_matrix(susun_14, susun_11))
    print("Classification report:\n", classification_report(susun_14, susun_11, zero_division=0))
    susun_05 = export_text(susun_10, feature_names=susun_08, decimals=2)
    print("Aturan pohon:\n", susun_05)
    susun_09 = np.argsort(susun_10.feature_importances_)[::-1]
    print("Urutan kontribusi fitur:")
    for susun_06 in susun_09:
        print(f"{susun_08[susun_06]} = {susun_10.feature_importances_[susun_06]:.4f}")
    print("Probabilitas kelas positif (5 data):", np.round(susun_12[:5], 3))
    print("Jumlah aturan leaf:", susun_10.get_n_leaves())
    assert susun_10.get_depth() <= 5
    assert np.isfinite(susun_12).all()
    print("Pohon keputusan berhasil dievaluasi.")

if __name__ == "__main__":
    susun_07()
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.
# Representasi teks memudahkan pembacaan keputusan yang dipelajari.
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.
# Representasi teks memudahkan pembacaan keputusan yang dipelajari.
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.
# Representasi teks memudahkan pembacaan keputusan yang dipelajari.
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.
# Representasi teks memudahkan pembacaan keputusan yang dipelajari.
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.
# Representasi teks memudahkan pembacaan keputusan yang dipelajari.
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.
# Representasi teks memudahkan pembacaan keputusan yang dipelajari.
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.
# Representasi teks memudahkan pembacaan keputusan yang dipelajari.

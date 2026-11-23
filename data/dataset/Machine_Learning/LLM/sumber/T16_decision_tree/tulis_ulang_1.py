import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

olah_01, olah_12 = make_classification(n_samples=780, n_features=7, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=79)
olah_07 = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
olah_03, olah_02, olah_14, olah_13 = train_test_split(
    olah_01, olah_12, test_size=0.24, stratify=olah_12, random_state=79
)
olah_09 = DecisionTreeClassifier(criterion="gini", max_depth=4,
                               min_samples_leaf=5, random_state=79)
olah_09.fit(olah_03, olah_14)
olah_10 = olah_09.predict(olah_02)
olah_11 = olah_09.predict_proba(olah_02)[:, 1]
olah_04 = accuracy_score(olah_13, olah_10)
print("=== HASIL POHON KLASIFIKASI ===")
print("Jumlah sampel:", len(olah_01), "| fitur:", olah_01.shape[1])
print("Kedalaman pohon aktual:", olah_09.get_depth())
print("Jumlah daun:", olah_09.get_n_leaves())
print("Akurasi pengujian:", round(olah_04, 4))
print("Confusion matrix:\n", confusion_matrix(olah_13, olah_10))
print("Classification report:\n", classification_report(olah_13, olah_10, zero_division=0))
olah_05 = export_text(olah_09, feature_names=olah_07, decimals=2)
print("Aturan pohon:\n", olah_05)
olah_08 = np.argsort(olah_09.feature_importances_)[::-1]
print("Urutan kontribusi fitur:")
for olah_06 in olah_08:
    print(f"{olah_07[olah_06]} = {olah_09.feature_importances_[olah_06]:.4f}")
print("Probabilitas kelas positif (5 data):", np.round(olah_11[:5], 3))
print("Jumlah aturan leaf:", olah_09.get_n_leaves())
assert olah_09.get_depth() <= 4
assert np.isfinite(olah_11).all()
print("Pohon keputusan berhasil dievaluasi.")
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
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.
# Representasi teks memudahkan pembacaan keputusan yang dipelajari.
# Pohon membentuk aturan berbasis ambang untuk memisahkan kelas.
# Pembatasan kedalaman membantu menahan kompleksitas model.

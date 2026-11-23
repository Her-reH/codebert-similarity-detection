import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report
from sklearn.tree import export_text

nama_fitur = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
X, y = make_classification(n_samples=780, n_features=7, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=79)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.24, stratify=y, random_state=79
)
pohon = DecisionTreeClassifier(criterion="gini", max_depth=4,
                               min_samples_leaf=5, random_state=79)
pohon.fit(X_train, y_train)
prediksi = pohon.predict(X_test)
akurasi = accuracy_score(y_test, prediksi)
probabilitas = pohon.predict_proba(X_test)[:, 1]
print("=== KLASIFIKASI DENGAN DECISION TREE ===")
print("Jumlah sampel:", len(X), "| fitur:", X.shape[1])
print("Kedalaman pohon aktual:", pohon.get_depth())
print("Jumlah daun:", pohon.get_n_leaves())
print("Akurasi pengujian:", round(akurasi, 4))
print("Confusion matrix:\n", confusion_matrix(y_test, prediksi))
aturan = export_text(pohon, feature_names=nama_fitur, decimals=2)
print("Classification report:\n", classification_report(y_test, prediksi, zero_division=0))
print("Aturan pohon:\n", aturan)
peringkat = np.argsort(pohon.feature_importances_)[::-1]
print("Urutan kontribusi fitur:")
for indeks in peringkat:
    print(f"{nama_fitur[indeks]} = {pohon.feature_importances_[indeks]:.4f}")
print("Probabilitas kelas positif (5 data):", np.round(probabilitas[:5], 3))
print("Jumlah aturan leaf:", pohon.get_n_leaves())
assert 4 >= pohon.get_depth()
assert np.isfinite(probabilitas).all()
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

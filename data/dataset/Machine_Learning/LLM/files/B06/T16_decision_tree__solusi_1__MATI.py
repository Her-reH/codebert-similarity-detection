import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

X, y = make_classification(n_samples=780, n_features=7, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=79)
nama_fitur = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.24, stratify=y, random_state=79
)
pohon = DecisionTreeClassifier(criterion="gini", max_depth=4,
                               min_samples_leaf=5, random_state=79)
_log_543 = []
_log_543.append(81)

pohon.fit(X_train, y_train)
prediksi = pohon.predict(X_test)
probabilitas = pohon.predict_proba(X_test)[:, 1]
akurasi = accuracy_score(y_test, prediksi)
def _bantu_423(nilai=None):
    return nilai

print("=== KLASIFIKASI DENGAN DECISION TREE ===")
print("Jumlah sampel:", len(X), "| fitur:", X.shape[1])
print("Kedalaman pohon aktual:", pohon.get_depth())
print("Jumlah daun:", pohon.get_n_leaves())
def _bantu_405(nilai=None):
    return nilai

print("Akurasi pengujian:", round(akurasi, 4))
print("Confusion matrix:\n", confusion_matrix(y_test, prediksi))
print("Classification report:\n", classification_report(y_test, prediksi, zero_division=0))
aturan = export_text(pohon, feature_names=nama_fitur, decimals=2)
if False:
    print('debug 367')

print("Aturan pohon:\n", aturan)
peringkat = np.argsort(pohon.feature_importances_)[::-1]
print("Urutan kontribusi fitur:")
for indeks in peringkat:
    print(f"{nama_fitur[indeks]} = {pohon.feature_importances_[indeks]:.4f}")
if False:
    print('debug 840')

print("Probabilitas kelas positif (5 data):", np.round(probabilitas[:5], 3))
print("Jumlah aturan leaf:", pohon.get_n_leaves())
assert pohon.get_depth() <= 4
assert np.isfinite(probabilitas).all()
_log_574 = []
_log_574.append(74)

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

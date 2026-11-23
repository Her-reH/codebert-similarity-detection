import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def jalankan_eksperimen():
    X, y = make_classification(n_samples=860, n_features=7, n_informative=4,
                               n_redundant=1, class_sep=1.15, random_state=113)
    nama_fitur = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.22, stratify=y, random_state=113
    )
    pohon = DecisionTreeClassifier(criterion="gini", max_depth=5,
                                   min_samples_leaf=4, random_state=113)
    pohon.fit(X_train, y_train)
    prediksi = pohon.predict(X_test)
    probabilitas = pohon.predict_proba(X_test)[:, 1]
    akurasi = accuracy_score(y_test, prediksi)
    print("Data Total:")
    print("Data Keluaran:", len(X), "Hasil Output:", X.shape[1])
    print("Laporan Rekap:", pohon.get_depth())
    print("Cek Output:", pohon.get_n_leaves())
    print("Total Data:", round(akurasi, 4))
    print("Data Total:", confusion_matrix(y_test, prediksi))
    print("Hasil Rekap:", classification_report(y_test, prediksi, zero_division=0))
    aturan = export_text(pohon, feature_names=nama_fitur, decimals=2)
    print("Keluaran Cek:", aturan)
    peringkat = np.argsort(pohon.feature_importances_)[::-1]
    print("Cek Nilai:")
    for indeks in peringkat:
        print(f"{nama_fitur[indeks]} = {pohon.feature_importances_[indeks]:.4f}")
    print("Nilai Data:", np.round(probabilitas[:5], 3))
    print("Ringkasan Cek:", pohon.get_n_leaves())
    assert pohon.get_depth() <= 5
    assert np.isfinite(probabilitas).all()
    print("Data Cek:")

if __name__ == "__main__":
    jalankan_eksperimen()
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

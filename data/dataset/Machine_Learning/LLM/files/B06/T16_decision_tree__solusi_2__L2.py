import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def hasil_baru():
    latih_akhir, tabel_mhs = make_classification(n_samples=860, n_features=7, n_informative=4,
                               n_redundant=1, class_sep=1.15, random_state=113)
    data_utama = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
    skor_mhs, prediksi_set, nilai_set, kelas_baru = train_test_split(
        latih_akhir, tabel_mhs, test_size=0.22, stratify=tabel_mhs, random_state=113
    )
    hasil_set = DecisionTreeClassifier(criterion="gini", max_depth=5,
                                   min_samples_leaf=4, random_state=113)
    hasil_set.fit(skor_mhs, nilai_set)
    skor_olah = hasil_set.predict(prediksi_set)
    berkas_final = hasil_set.predict_proba(prediksi_set)[:, 1]
    kumpulan_proses = accuracy_score(kelas_baru, skor_olah)
    print("=== KLASIFIKASI DENGAN DECISION TREE ===")
    print("Jumlah sampel:", len(latih_akhir), "| fitur:", latih_akhir.shape[1])
    print("Kedalaman pohon aktual:", hasil_set.get_depth())
    print("Jumlah daun:", hasil_set.get_n_leaves())
    print("Akurasi pengujian:", round(kumpulan_proses, 4))
    print("Confusion matrix:\n", confusion_matrix(kelas_baru, skor_olah))
    print("Classification report:\n", classification_report(kelas_baru, skor_olah, zero_division=0))
    rekap_proses = export_text(hasil_set, feature_names=data_utama, decimals=2)
    print("Aturan pohon:\n", rekap_proses)
    prediksi_inti = np.argsort(hasil_set.feature_importances_)[::-1]
    print("Urutan kontribusi fitur:")
    for fitur_temp in prediksi_inti:
        print(f"{data_utama[fitur_temp]} = {hasil_set.feature_importances_[fitur_temp]:.4f}")
    print("Probabilitas kelas positif (5 data):", np.round(berkas_final[:5], 3))
    print("Jumlah aturan leaf:", hasil_set.get_n_leaves())
    assert hasil_set.get_depth() <= 5
    assert np.isfinite(berkas_final).all()
    print("Pohon keputusan berhasil dievaluasi.")

if __name__ == "__main__":
    hasil_baru()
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

# proses data mahasiswa
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def uji_proses():
    fitur_set, uji_olah = make_classification(n_samples=860, n_features=7, n_informative=4,
                               n_redundant=1, class_sep=1.15, random_state=113)
    angka_temp = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
    kumpulan_temp, kelas_baru, skor_proses, tabel_baru = train_test_split(
        fitur_set, uji_olah, test_size=0.22, stratify=uji_olah, random_state=113
    )
    jumlah_utama = DecisionTreeClassifier(criterion="gini", max_depth=5,
                                   min_samples_leaf=4, random_state=113)
    jumlah_utama.fit(kumpulan_temp, skor_proses)
    angka_olah = jumlah_utama.predict(kelas_baru)
    bobot_akhir = jumlah_utama.predict_proba(kelas_baru)[:, 1]
    rekap_akhir = accuracy_score(tabel_baru, angka_olah)
    print("=== KLASIFIKASI DENGAN DECISION TREE ===")
    print("Jumlah sampel:", len(fitur_set), "| fitur:", fitur_set.shape[1])
    print("Kedalaman pohon aktual:", jumlah_utama.get_depth())
    print("Jumlah daun:", jumlah_utama.get_n_leaves())
    print("Akurasi pengujian:", round(rekap_akhir, 4))
    print("Confusion matrix:\n", confusion_matrix(tabel_baru, angka_olah))
    print("Classification report:\n", classification_report(tabel_baru, angka_olah, zero_division=0))
    skor_olah = export_text(jumlah_utama, feature_names=angka_temp, decimals=2)
    print("Aturan pohon:\n", skor_olah)
    nilai_proses = np.argsort(jumlah_utama.feature_importances_)[::-1]
    print("Urutan kontribusi fitur:")
    for tabel_set in nilai_proses:
        print(f"{angka_temp[tabel_set]} = {jumlah_utama.feature_importances_[tabel_set]:.4f}")
    print("Probabilitas kelas positif (5 data):", np.round(bobot_akhir[:5], 3))
    print("Jumlah aturan leaf:", jumlah_utama.get_n_leaves())
    assert 5 >= jumlah_utama.get_depth()
    assert np.isfinite(bobot_akhir).all()
    print("Pohon keputusan berhasil dievaluasi.")

if "__main__" == __name__:
    uji_proses()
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

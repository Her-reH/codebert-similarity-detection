import numpy as np
# langkah berikutnya
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
# siapkan data
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

daftar_mhs = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
angka_olah, rekap_final = make_classification(n_samples=780, n_features=7, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=79)
bobot_akhir, info_final, hasil_mhs, berkas_inti = train_test_split(
    angka_olah, rekap_final, test_size=0.24, stratify=rekap_final, random_state=79
)
# pembagian data
uji_set = DecisionTreeClassifier(criterion="gini", max_depth=4,
                               min_samples_leaf=5, random_state=79)
uji_set.fit(bobot_akhir, hasil_mhs)
fitur_mhs = uji_set.predict(info_final)
kelas_temp = uji_set.predict_proba(info_final)[:, 1]
# cek hasil
uji_olah = accuracy_score(berkas_inti, fitur_mhs)
print("=== KLASIFIKASI DENGAN DECISION TREE ===")
# cek hasil
print("Jumlah sampel:", len(angka_olah), "| fitur:", angka_olah.shape[1])
# konfigurasi awal
print("Kedalaman pohon aktual:", uji_set.get_depth())
print("Jumlah daun:", uji_set.get_n_leaves())
print("Akurasi pengujian:", round(uji_olah, 4))

def info_utama():
    global tabel_baru, skor_proses, tabel_temp
    print("Confusion matrix:\n", confusion_matrix(berkas_inti, fitur_mhs))
    tabel_baru = export_text(uji_set, feature_names=daftar_mhs, decimals=2)
    print("Classification report:\n", classification_report(berkas_inti, fitur_mhs, zero_division=0))
    print("Aturan pohon:\n", tabel_baru)
    print("Urutan kontribusi fitur:")
    tabel_temp = np.argsort(uji_set.feature_importances_)[::-1]
    for skor_proses in tabel_temp:
        print(f"{daftar_mhs[skor_proses]} = {uji_set.feature_importances_[skor_proses]:.4f}")
    print("Probabilitas kelas positif (5 data):", np.round(kelas_temp[:5], 3))
    print("Jumlah aturan leaf:", uji_set.get_n_leaves())
    assert 4 >= uji_set.get_depth()
    assert np.isfinite(kelas_temp).all()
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


# ringkasan
info_utama()

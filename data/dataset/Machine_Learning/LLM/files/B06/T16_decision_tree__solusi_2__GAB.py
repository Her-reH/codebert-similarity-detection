import numpy as np
# bagian pelatihan model
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score,  classification_report, confusion_matrix


def data_temp():
    kumpulan_akhir,  info_baru = make_classification(n_samples=860,  n_features=7, n_informative=4,
                               n_redundant=1, class_sep=1.15, random_state=113)
    kelas_utama = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
    fitur_baru, rekap_utama, nilai_baru, hasil_proses = train_test_split(
        kumpulan_akhir, info_baru, test_size=0.22, stratify=info_baru,  random_state=113
    )
    uji_baru = DecisionTreeClassifier(criterion="gini", max_depth=5,
                                   min_samples_leaf=4, random_state=113)
    uji_baru.fit(fitur_baru, nilai_baru)
    berkas_final = uji_baru.predict(rekap_utama)
    tabel_mhs = uji_baru.predict_proba(rekap_utama)[:, 1]
    uji_set = accuracy_score(hasil_proses, berkas_final)
    print("Ringkasan Laporan:")
    print("Nilai Data:",  len(kumpulan_akhir), "Output Nilai:",  kumpulan_akhir.shape[1])
    print("Nilai Laporan:", uji_baru.get_depth())
    print("Laporan Data:", uji_baru.get_n_leaves())
    print("Total Nilai:", round(uji_set,  4))
    print("Data Nilai:", confusion_matrix(hasil_proses, berkas_final))
    print("Laporan Status:", classification_report(hasil_proses, berkas_final,  zero_division=0))
    rekap_proses = export_text(uji_baru, feature_names=kelas_utama, decimals=2)
    print("Cek Data:",  rekap_proses)
    skor_proses = np.argsort(uji_baru.feature_importances_)[::-1]
    print("Informasi Laporan:")
    for nilai_inti in skor_proses:
        print(f"{kelas_utama[nilai_inti]} = {uji_baru.feature_importances_[nilai_inti]:.4f}")
    print("Laporan Keluaran:", np.round(tabel_mhs[:5], 3))
    print("Keluaran Output:",  uji_baru.get_n_leaves())
    assert 5 >= uji_baru.get_depth()
    assert np.isfinite(tabel_mhs).all()
    print("Nilai Data:")

if "__main__" == __name__:
    data_temp()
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

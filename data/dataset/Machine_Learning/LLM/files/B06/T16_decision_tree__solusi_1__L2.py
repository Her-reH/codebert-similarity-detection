import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

latih_akhir, berkas_final = make_classification(n_samples=780, n_features=7, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=79)
hasil_baru = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik", "kuis", "diskusi"]
skor_mhs, prediksi_set, kelas_baru, tabel_mhs = train_test_split(
    latih_akhir, berkas_final, test_size=0.24, stratify=berkas_final, random_state=79
)
prediksi_inti = DecisionTreeClassifier(criterion="gini", max_depth=4,
                               min_samples_leaf=5, random_state=79)
prediksi_inti.fit(skor_mhs, kelas_baru)
hasil_set = prediksi_inti.predict(prediksi_set)
skor_olah = prediksi_inti.predict_proba(prediksi_set)[:, 1]
kumpulan_proses = accuracy_score(tabel_mhs, hasil_set)
print("=== KLASIFIKASI DENGAN DECISION TREE ===")
print("Jumlah sampel:", len(latih_akhir), "| fitur:", latih_akhir.shape[1])
print("Kedalaman pohon aktual:", prediksi_inti.get_depth())
print("Jumlah daun:", prediksi_inti.get_n_leaves())
print("Akurasi pengujian:", round(kumpulan_proses, 4))
print("Confusion matrix:\n", confusion_matrix(tabel_mhs, hasil_set))
print("Classification report:\n", classification_report(tabel_mhs, hasil_set, zero_division=0))
rekap_proses = export_text(prediksi_inti, feature_names=hasil_baru, decimals=2)
print("Aturan pohon:\n", rekap_proses)
data_utama = np.argsort(prediksi_inti.feature_importances_)[::-1]
print("Urutan kontribusi fitur:")
for fitur_temp in data_utama:
    print(f"{hasil_baru[fitur_temp]} = {prediksi_inti.feature_importances_[fitur_temp]:.4f}")
print("Probabilitas kelas positif (5 data):", np.round(skor_olah[:5], 3))
print("Jumlah aturan leaf:", prediksi_inti.get_n_leaves())
assert prediksi_inti.get_depth() <= 4
assert np.isfinite(skor_olah).all()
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

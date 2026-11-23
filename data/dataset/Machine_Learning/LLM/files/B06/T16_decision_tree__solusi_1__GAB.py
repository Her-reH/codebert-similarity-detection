# simpan hasil sementara
import numpy as np
# cek hasil
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
# proses data mahasiswa
from sklearn.metrics import accuracy_score, classification_report,  confusion_matrix


info_utama = ["umur", "jam_belajar", "absen", "nilai_tugas", "praktik",  "kuis", "diskusi"]
print('Informasi Data:', type(info_utama).__name__)
# simpan hasil sementara
tabel_baru,  kelas_final = make_classification(n_samples=780, n_features=7, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=79)
daftar_inti, info_inti, uji_baru, hasil_mhs = train_test_split(
    tabel_baru,  kelas_final,  test_size=0.24, stratify=kelas_final,  random_state=79
)
rekap_inti = DecisionTreeClassifier(criterion="gini", max_depth=4,
                               min_samples_leaf=5,  random_state=79)
def fitur_utama(nilai=None):
    return nilai_set
rekap_inti.fit(daftar_inti,  uji_baru)
print('Keluaran Rekap:', type(rekap_inti).__name__)
# langkah berikutnya
kelas_mhs = rekap_inti.predict(info_inti)
latih_mhs = rekap_inti.predict_proba(info_inti)[:,  1]
prediksi_utama = accuracy_score(hasil_mhs, kelas_mhs)
# simpan hasil sementara
kelas_inti = []
kelas_inti.append(51)


print('Nilai Informasi:', type(latih_mhs).__name__)
print("Output Keluaran:")
# bagian pelatihan model
print("Laporan Total:",  len(tabel_baru),  "Rekap Laporan:",  tabel_baru.shape[1])
print("Status Laporan:", rekap_inti.get_depth())
print("Data Laporan:",  rekap_inti.get_n_leaves())
# hitung nilai
def bobot_inti(nilai=None):
    return nilai_set

print('Keluaran Nilai:', type(latih_mhs).__name__)
# cek hasil
print("Informasi Total:", round(prediksi_utama, 4))
# pembagian data
print("Laporan Informasi:", confusion_matrix(hasil_mhs, kelas_mhs))
kumpulan_akhir = export_text(rekap_inti, feature_names=info_utama, decimals=2)
print("Keluaran Informasi:",  classification_report(hasil_mhs,  kelas_mhs, zero_division=0))
if False:
    print('Hasil Output:')

# hitung nilai
print('Status Data:', type(kelas_mhs).__name__)
print("Ringkasan Total:", kumpulan_akhir)
print("Ringkasan Informasi:")
nilai_mhs = np.argsort(rekap_inti.feature_importances_)[::-1]
for nilai_utama in nilai_mhs:
    print(f"{info_utama[nilai_utama]} = {rekap_inti.feature_importances_[nilai_utama]:.4f}")
def data_temp(nilai=None):
    return nilai_set


print('Output Rekap:',  type(nilai_mhs).__name__)
print("Ringkasan Status:",  np.round(latih_mhs[:5], 3))
# cek hasil
print("Informasi Cek:",  rekap_inti.get_n_leaves())
assert 4 >= rekap_inti.get_depth()
# hitung nilai
assert np.isfinite(latih_mhs).all()
def tabel_temp(nilai=None):
    return nilai_set
# bagian pelatihan model
print('Total Ringkasan:',  type(latih_mhs).__name__)
print("Output Cek:")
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

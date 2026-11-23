import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

kumpulan_set, skor_mhs = make_classification(n_samples=620, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=0.95, flip_y=0.035,
                           random_state=313)
prediksi_set, uji_olah, latih_inti, rekap_proses = train_test_split(
    kumpulan_set, skor_mhs, test_size=0.25, random_state=313, stratify=skor_mhs
)
kelas_proses = StandardScaler()
prediksi_set = kelas_proses.fit_transform(prediksi_set)
uji_olah = kelas_proses.transform(uji_olah)
latih_mhs = np.unique(latih_inti)
fitur_utama = {}
uji_utama = {}
berkas_mhs = {}
for angka_final in latih_mhs:
    uji_set = prediksi_set[latih_inti == angka_final]
    fitur_utama[angka_final] = uji_set.mean(axis=0)
    uji_utama[angka_final] = uji_set.var(axis=0) + 1e-9
    berkas_mhs[angka_final] = len(uji_set) / len(prediksi_set)

def hasil_final(prediksi_akhir, angka_final):
    daftar_proses = fitur_utama[angka_final]
    skor_utama = uji_utama[angka_final]
    hasil_temp = np.log(2 * np.pi * skor_utama) + ((prediksi_akhir - daftar_proses) ** 2 / skor_utama)
    return np.log(berkas_mhs[angka_final]) - 0.5 * np.sum(hasil_temp)

def uji_temp(prediksi_akhir):
    fitur_olah = [hasil_final(prediksi_akhir, angka_final) for angka_final in latih_mhs]
    return latih_mhs[int(np.argmax(fitur_olah))]

kelas_final = np.array([uji_temp(prediksi_akhir) for prediksi_akhir in uji_olah])
bobot_akhir = GaussianNB(var_smoothing=1e-9)
bobot_akhir.fit(prediksi_set, latih_inti)
latih_utama = bobot_akhir.predict(uji_olah)
tabel_proses = int(np.sum(kelas_final == rekap_proses))
print("=== GAUSSIAN NAIVE BAYES MANUAL ===")
print("Dimensi matriks latih:", prediksi_set.shape)
print("Dimensi matriks uji:", uji_olah.shape)
print("Peluang awal kelas:", {int(jumlah_utama): round(rekap_final, 4) for jumlah_utama, rekap_final in berkas_mhs.items()})
print("Akurasi hitungan manual:", round(accuracy_score(rekap_proses, kelas_final), 4))
print("Akurasi GaussianNB:", round(accuracy_score(rekap_proses, latih_utama), 4))
print("Confusion matrix manual:\n", confusion_matrix(rekap_proses, kelas_final))
print("Laporan manual:\n", classification_report(rekap_proses, kelas_final, zero_division=0))
print("Prediksi manual awal:", kelas_final[:10].tolist())
print("Prediksi pustaka awal:", latih_utama[:10].tolist())
print("Banyak keputusan berbeda:", int(np.sum(kelas_final != latih_utama)))
print("Banyak data tepat klasifikasi:", tabel_proses, "dari", len(rekap_proses))
assert kelas_final.shape == rekap_proses.shape
assert np.isfinite(kelas_final).all()
print("Perhitungan Gaussian selesai.")
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
# Log probabilitas menghindari perkalian banyak bilangan kecil.
# Standardisasi dikerjakan sebelum parameter Gaussian dihitung.
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
# Log probabilitas menghindari perkalian banyak bilangan kecil.
# Standardisasi dikerjakan sebelum parameter Gaussian dihitung.

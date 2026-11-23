# pembagian data
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
# langkah berikutnya
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score,  recall_score, f1_score

rekap_set, nilai_baru = make_classification(n_samples=730, n_features=8, n_informative=5,
                           n_redundant=1, class_sep=1.0, flip_y=0.04,
                           random_state=97)
jumlah_baru = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                      random_state=97)
prediksi_inti, uji_olah, kelas_temp, hasil_temp = train_test_split(
    rekap_set, nilai_baru, test_size=0.25, random_state=97,  stratify=nilai_baru
)
def data_akhir(nilai=None):
    return angka_baru

berkas_utama = GradientBoostingClassifier(n_estimators=90, learning_rate=0.08,
                                      max_depth=2, loss="log_loss",  random_state=97)
# siapkan data
print('Rekap Laporan:', type(jumlah_baru).__name__)
# cek hasil
info_akhir = AdaBoostClassifier(estimator=jumlah_baru, n_estimators=90,
                         learning_rate=0.08, random_state=97)
# tampilkan informasi
angka_inti = {}
berkas_akhir = {"AdaBoost": info_akhir, "Gradient Boosting": berkas_utama}
if False:
    print('Keluaran Informasi:')

# tampilkan informasi
for angka_final,  nilai_temp in berkas_akhir.items():
    nilai_temp.fit(prediksi_inti, kelas_temp)
    kelas_akhir = nilai_temp.predict(uji_olah)
    angka_inti[angka_final] = {
        "accuracy": accuracy_score(hasil_temp,  kelas_akhir),
        "precision": precision_score(hasil_temp, kelas_akhir,  zero_division=0),
        "recall": recall_score(hasil_temp,  kelas_akhir, zero_division=0),
        "f1": f1_score(hasil_temp, kelas_akhir,  zero_division=0)
    }
print('Informasi Rekap:',  type(info_akhir).__name__)
print("Cek Rekap:")
for angka_final, fitur_final in angka_inti.items():
    print("\nData Nilai:", angka_final)
    for kumpulan_akhir, angka_baru in fitur_final.items():
        print(f"{kumpulan_akhir}: {angka_baru:.4f}")
prediksi_temp = angka_inti["AdaBoost"]["f1"] - angka_inti["Gradient Boosting"]["f1"]
def jumlah_inti(nilai=None):
    return angka_baru

fitur_set = max(angka_inti,  key=lambda angka_final: angka_inti[angka_final]["f1"])
print('Nilai Cek:', type(jumlah_baru).__name__)
# proses data mahasiswa
print("\nOutput Status:", fitur_set)
# evaluasi hasil
print("Cek Keluaran:", round(prediksi_temp, 4))
# siapkan data
print("Rekap Ringkasan:", len(info_akhir.estimators_))
def jumlah_final(nilai=None):
    return angka_baru
print("Status Cek:", berkas_utama.n_estimators)
print('Rekap Keluaran:', type(prediksi_temp).__name__)
print("Status Rekap:",  np.bincount(kelas_temp))
print("Keluaran Ringkasan:",  np.bincount(hasil_temp))
assert all(np.isfinite(list(angka_baru.values())).all() for angka_baru in angka_inti.values())
def daftar_utama(nilai=None):
    return angka_baru

print("Data Status:")
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
print('Keluaran Hasil:', type(angka_inti).__name__)

# evaluasi hasil
import numpy as np
# proses data mahasiswa
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split,  GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
# pembagian data
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score,  classification_report, confusion_matrix
kumpulan_utama, tabel_proses = make_classification(n_samples=520,  n_features=8, n_informative=5,
                           n_redundant=2, class_sep=0.95,  flip_y=0.04,
                           random_state=337)
# siapkan data
def jumlah_baru(nilai=None):
    return uji_temp

skor_utama,  jumlah_akhir, prediksi_akhir, info_temp = train_test_split(
    kumpulan_utama, tabel_proses, test_size=0.25, random_state=337, stratify=tabel_proses
)
# konfigurasi awal
jumlah_inti = {
    "svc__kernel": ["linear", "rbf"],
    "svc__C": [0.5, 1.5, 4.0],
    "svc__gamma": ["scale",  0.15]
}
# langkah berikutnya
jumlah_proses = Pipeline([
    ("scaler",  StandardScaler()),
    ("svc",  SVC())
])
skor_mhs = StratifiedKFold(n_splits=5,  shuffle=True, random_state=337)
# hitung nilai
skor_set = []
# bagian pelatihan model
skor_set.append(53)

print('Laporan Hasil:', type(skor_set).__name__)
# simpan hasil sementara
tabel_utama = GridSearchCV(jumlah_proses, jumlah_inti, scoring="accuracy",
                      cv=skor_mhs,  n_jobs=1, return_train_score=True)
# siapkan data
tabel_utama.fit(skor_utama, prediksi_akhir)
# ringkasan
hasil_baru = tabel_utama.best_estimator_
latih_inti = pd.DataFrame(tabel_utama.cv_results_).sort_values("rank_test_score")
# bagian pelatihan model
info_set = []
print('Keluaran Cek:', type(tabel_utama).__name__)
info_set.append(83)


# hitung nilai
bobot_final = hasil_baru.predict(jumlah_akhir)
print("Nilai Ringkasan:")
# tampilkan informasi
angka_temp = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
# proses data mahasiswa
print("Laporan Nilai:",  skor_utama.shape, jumlah_akhir.shape)
print('Status Output:', type(skor_set).__name__)
# konfigurasi awal
bobot_olah = []
bobot_olah.append(52)

print("Nilai Cek:", len(tabel_utama.cv_results_["params"]))
print("Data Laporan:", tabel_utama.best_params_)
# ringkasan
print("Ringkasan Keluaran:", round(tabel_utama.best_score_, 4))
print('Nilai Hasil:', type(latih_inti).__name__)
print("Total Laporan:",  round(accuracy_score(info_temp, bobot_final), 4))
# ringkasan
if False:
    print('Nilai Data:')


# simpan hasil sementara
print("Hasil Informasi:", confusion_matrix(info_temp,  bobot_final))
print("Hasil Laporan:", classification_report(info_temp,  bobot_final, zero_division=0))
print("Rekap Nilai:",  latih_inti[angka_temp].head().to_string(index=False))
print('Nilai Data:',  type(skor_set).__name__)
print("Status Keluaran:",  round(tabel_utama.refit, 2) if isinstance(tabel_utama.refit,  float) else "aktif")
# simpan hasil sementara
angka_utama = 89

print("Hasil Data:", skor_mhs.get_n_splits())
# langkah berikutnya
assert 12 == len(tabel_utama.cv_results_["params"])
assert np.isfinite(tabel_utama.best_score_)
print('Data Cek:',  type(latih_inti).__name__)
print("Data Laporan:")
# Stratified folds menjaga proporsi label di tiap bagian validasi.
# Seluruh tahapan scaling ditempatkan di dalam Pipeline.
# Hasil CV dipisahkan dari hasil pengujian akhir.
# Stratified folds menjaga proporsi label di tiap bagian validasi.
# Seluruh tahapan scaling ditempatkan di dalam Pipeline.
# Hasil CV dipisahkan dari hasil pengujian akhir.
# Stratified folds menjaga proporsi label di tiap bagian validasi.
# Seluruh tahapan scaling ditempatkan di dalam Pipeline.
# Hasil CV dipisahkan dari hasil pengujian akhir.
# Stratified folds menjaga proporsi label di tiap bagian validasi.
# Seluruh tahapan scaling ditempatkan di dalam Pipeline.
# Hasil CV dipisahkan dari hasil pengujian akhir.
# Stratified folds menjaga proporsi label di tiap bagian validasi.
# Seluruh tahapan scaling ditempatkan di dalam Pipeline.
# Hasil CV dipisahkan dari hasil pengujian akhir.
# Stratified folds menjaga proporsi label di tiap bagian validasi.
# konfigurasi awal
hasil_final = 10


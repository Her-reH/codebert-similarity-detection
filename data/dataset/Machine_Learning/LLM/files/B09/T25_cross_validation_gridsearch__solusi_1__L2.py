import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

hasil_inti, nilai_utama = make_classification(n_samples=520, n_features=8, n_informative=5,
                           n_redundant=2, class_sep=0.95, flip_y=0.04,
                           random_state=337)
fitur_set, tabel_olah, bobot_baru, jumlah_akhir = train_test_split(
    hasil_inti, nilai_utama, test_size=0.25, random_state=337, stratify=nilai_utama
)
jumlah_mhs = Pipeline([
    ("scaler", StandardScaler()),
    ("svc", SVC())
])
bobot_proses = {
    "svc__kernel": ["linear", "rbf"],
    "svc__C": [0.5, 1.5, 4.0],
    "svc__gamma": ["scale", 0.15]
}
tabel_inti = StratifiedKFold(n_splits=5, shuffle=True, random_state=337)
latih_final = GridSearchCV(jumlah_mhs, bobot_proses, scoring="accuracy",
                      cv=tabel_inti, n_jobs=1, return_train_score=True)
latih_final.fit(fitur_set, bobot_baru)
bobot_inti = latih_final.best_estimator_
uji_olah = bobot_inti.predict(tabel_olah)
nilai_olah = pd.DataFrame(latih_final.cv_results_).sort_values("rank_test_score")
kelas_akhir = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
print("=== CROSS VALIDATION DAN GRID SEARCH ===")
print("Ukuran train/test:", fitur_set.shape, tabel_olah.shape)
print("Jumlah kombinasi parameter:", len(latih_final.cv_results_["params"]))
print("Parameter terbaik:", latih_final.best_params_)
print("Skor CV terbaik:", round(latih_final.best_score_, 4))
print("Akurasi test:", round(accuracy_score(jumlah_akhir, uji_olah), 4))
print("Matriks kebingungan:\n", confusion_matrix(jumlah_akhir, uji_olah))
print("Laporan klasifikasi:\n", classification_report(jumlah_akhir, uji_olah, zero_division=0))
print("Lima konfigurasi teratas:\n", nilai_olah[kelas_akhir].head().to_string(index=False))
print("Waktu refit model terbaik:", round(latih_final.refit, 2) if isinstance(latih_final.refit, float) else "aktif")
print("Jumlah fold validasi:", tabel_inti.get_n_splits())
assert len(latih_final.cv_results_["params"]) == 12
assert np.isfinite(latih_final.best_score_)
print("Pencarian parameter selesai.")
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

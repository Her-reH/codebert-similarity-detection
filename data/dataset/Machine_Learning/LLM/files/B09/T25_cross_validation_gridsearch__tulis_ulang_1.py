import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

olah_01, olah_13 = make_classification(n_samples=520, n_features=8, n_informative=5,
                           n_redundant=2, class_sep=0.95, flip_y=0.04,
                           random_state=337)
olah_03, olah_02, olah_15, olah_14 = train_test_split(
    olah_01, olah_13, test_size=0.25, random_state=337, stratify=olah_13
)
olah_05 = Pipeline([
    ("scaler", StandardScaler()),
    ("svc", SVC())
])
olah_10 = {
    "svc__kernel": ["linear", "rbf"],
    "svc__C": [0.5, 1.5, 4.0],
    "svc__gamma": ["scale", 0.15]
}
olah_06 = StratifiedKFold(n_splits=5, shuffle=True, random_state=337)
olah_11 = GridSearchCV(olah_05, olah_10, scoring="accuracy",
                      cv=olah_06, n_jobs=1, return_train_score=True)
olah_11.fit(olah_03, olah_15)
olah_08 = olah_11.best_estimator_
olah_09 = olah_08.predict(olah_02)
olah_12 = pd.DataFrame(olah_11.cv_results_).sort_values("rank_test_score")
olah_07 = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
print("=== TUNING MODEL DENGAN VALIDASI SILANG ===")
print("Ukuran train/test:", olah_03.shape, olah_02.shape)
print("Jumlah kombinasi parameter:", len(olah_11.cv_results_["params"]))
print("Parameter terbaik:", olah_11.best_params_)
print("Skor CV terbaik:", round(olah_11.best_score_, 4))
print("Akurasi test:", round(accuracy_score(olah_14, olah_09), 4))
print("Matriks kebingungan:\n", confusion_matrix(olah_14, olah_09))
print("Laporan klasifikasi:\n", classification_report(olah_14, olah_09, zero_division=0))
print("Lima konfigurasi teratas:\n", olah_12[olah_07].head().to_string(index=False))
print("Waktu refit model terbaik:", round(olah_11.refit, 2) if isinstance(olah_11.refit, float) else "aktif")
print("Jumlah fold validasi:", olah_06.get_n_splits())
assert len(olah_11.cv_results_["params"]) == 12
assert np.isfinite(olah_11.best_score_)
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

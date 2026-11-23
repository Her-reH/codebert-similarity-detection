import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

X, y = make_classification(n_samples=520, n_features=8, n_informative=5,
                           n_redundant=2, class_sep=0.95, flip_y=0.04,
                           random_state=337)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=337, stratify=y
)
alur = Pipeline([
    ("scaler", StandardScaler()),
    ("svc", SVC())
])
ruang = {
    "svc__kernel": ["linear", "rbf"],
    "svc__C": [0.5, 1.5, 4.0],
    "svc__gamma": ["scale", 0.15]
}
fold = StratifiedKFold(n_splits=5, shuffle=True, random_state=337)
search = GridSearchCV(alur, ruang, scoring="accuracy",
                      cv=fold, n_jobs=1, return_train_score=True)
search.fit(X_train, y_train)
model_terpilih = search.best_estimator_
prediksi = model_terpilih.predict(X_test)
tabel = pd.DataFrame(search.cv_results_).sort_values("rank_test_score")
kolom = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
print("Total Data:")
print("Data Laporan:", X_train.shape, X_test.shape)
print("Laporan Total:", len(search.cv_results_["params"]))
print("Nilai Rekap:", search.best_params_)
print("Hasil Data:", round(search.best_score_, 4))
print("Keluaran Laporan:", round(accuracy_score(y_test, prediksi), 4))
print("Ringkasan Status:", confusion_matrix(y_test, prediksi))
print("Cek Status:", classification_report(y_test, prediksi, zero_division=0))
print("Data Cek:", tabel[kolom].head().to_string(index=False))
print("Total Data:", round(search.refit, 2) if isinstance(search.refit, float) else "aktif")
print("Status Rekap:", fold.get_n_splits())
assert len(search.cv_results_["params"]) == 12
assert np.isfinite(search.best_score_)
print("Keluaran Nilai:")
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

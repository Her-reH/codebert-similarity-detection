import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification
from sklearn.svm import SVC
from sklearn.model_selection import StratifiedKFold
import pandas as pd
from sklearn.pipeline import Pipeline

X, y = make_classification(n_samples=520, n_features=8, n_informative=5,
                           n_redundant=2, class_sep=0.95, flip_y=0.04,
                           random_state=337)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=337, stratify=y
)
ruang = {
    "svc__kernel": ["linear", "rbf"],
    "svc__C": [0.5, 1.5, 4.0],
    "svc__gamma": ["scale", 0.15]
}
alur = Pipeline([
    ("scaler", StandardScaler()),
    ("svc", SVC())
])
fold = StratifiedKFold(n_splits=5, shuffle=True, random_state=337)
search = GridSearchCV(alur, ruang, scoring="accuracy",
                      cv=fold, n_jobs=1, return_train_score=True)
search.fit(X_train, y_train)
model_terpilih = search.best_estimator_
tabel = pd.DataFrame(search.cv_results_).sort_values("rank_test_score")
prediksi = model_terpilih.predict(X_test)
print("=== CROSS VALIDATION DAN GRID SEARCH ===")
kolom = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
print("Ukuran train/test:", X_train.shape, X_test.shape)
print("Jumlah kombinasi parameter:", len(search.cv_results_["params"]))
print("Parameter terbaik:", search.best_params_)
print("Skor CV terbaik:", round(search.best_score_, 4))
print("Akurasi test:", round(accuracy_score(y_test, prediksi), 4))
print("Matriks kebingungan:\n", confusion_matrix(y_test, prediksi))
print("Laporan klasifikasi:\n", classification_report(y_test, prediksi, zero_division=0))
print("Lima konfigurasi teratas:\n", tabel[kolom].head().to_string(index=False))
print("Waktu refit model terbaik:", round(search.refit, 2) if isinstance(search.refit, float) else "aktif")
print("Jumlah fold validasi:", fold.get_n_splits())
assert 12 == len(search.cv_results_["params"])
assert np.isfinite(search.best_score_)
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

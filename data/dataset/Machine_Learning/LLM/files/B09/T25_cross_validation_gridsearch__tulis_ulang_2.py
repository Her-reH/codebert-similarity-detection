import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def susun_07():
    susun_01, susun_14 = make_classification(n_samples=640, n_features=8, n_informative=5,
                               n_redundant=2, class_sep=1.15, flip_y=0.04,
                               random_state=373)
    susun_03, susun_02, susun_16, susun_15 = train_test_split(
        susun_01, susun_14, test_size=0.22, random_state=373, stratify=susun_14
    )
    susun_05 = Pipeline([
        ("scaler", StandardScaler()),
        ("svc", SVC())
    ])
    susun_11 = {
        "svc__kernel": ["linear", "rbf"],
        "svc__C": [0.5, 1.5, 4.0],
        "svc__gamma": ["scale", 0.15]
    }
    susun_06 = StratifiedKFold(n_splits=5, shuffle=True, random_state=373)
    susun_12 = GridSearchCV(susun_05, susun_11, scoring="accuracy",
                          cv=susun_06, n_jobs=1, return_train_score=True)
    susun_12.fit(susun_03, susun_16)
    susun_09 = susun_12.best_estimator_
    susun_10 = susun_09.predict(susun_02)
    susun_13 = pd.DataFrame(susun_12.cv_results_).sort_values("rank_test_score")
    susun_08 = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
    print("=== TUNING MODEL DENGAN VALIDASI SILANG ===")
    print("Ukuran train/test:", susun_03.shape, susun_02.shape)
    print("Jumlah kombinasi parameter:", len(susun_12.cv_results_["params"]))
    print("Parameter terbaik:", susun_12.best_params_)
    print("Skor CV terbaik:", round(susun_12.best_score_, 4))
    print("Akurasi test:", round(accuracy_score(susun_15, susun_10), 4))
    print("Matriks kebingungan:\n", confusion_matrix(susun_15, susun_10))
    print("Laporan klasifikasi:\n", classification_report(susun_15, susun_10, zero_division=0))
    print("Lima konfigurasi teratas:\n", susun_13[susun_08].head().to_string(index=False))
    print("Waktu refit model terbaik:", round(susun_12.refit, 2) if isinstance(susun_12.refit, float) else "aktif")
    print("Jumlah fold validasi:", susun_06.get_n_splits())
    assert len(susun_12.cv_results_["params"]) == 12
    assert np.isfinite(susun_12.best_score_)
    print("Pencarian parameter selesai.")

if __name__ == "__main__":
    susun_07()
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

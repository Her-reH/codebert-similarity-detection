import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def kelas_akhir():
    hasil_inti, jumlah_akhir = make_classification(n_samples=640, n_features=8, n_informative=5,
                               n_redundant=2, class_sep=1.15, flip_y=0.04,
                               random_state=373)
    fitur_set, tabel_olah, berkas_final, bobot_baru = train_test_split(
        hasil_inti, jumlah_akhir, test_size=0.22, random_state=373, stratify=jumlah_akhir
    )
    jumlah_mhs = Pipeline([
        ("scaler", StandardScaler()),
        ("svc", SVC())
    ])
    latih_final = {
        "svc__kernel": ["linear", "rbf"],
        "svc__C": [0.5, 1.5, 4.0],
        "svc__gamma": ["scale", 0.15]
    }
    tabel_inti = StratifiedKFold(n_splits=5, shuffle=True, random_state=373)
    nilai_olah = GridSearchCV(jumlah_mhs, latih_final, scoring="accuracy",
                          cv=tabel_inti, n_jobs=1, return_train_score=True)
    nilai_olah.fit(fitur_set, berkas_final)
    uji_olah = nilai_olah.best_estimator_
    bobot_proses = uji_olah.predict(tabel_olah)
    nilai_utama = pd.DataFrame(nilai_olah.cv_results_).sort_values("rank_test_score")
    bobot_inti = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
    print("=== CROSS VALIDATION DAN GRID SEARCH ===")
    print("Ukuran train/test:", fitur_set.shape, tabel_olah.shape)
    print("Jumlah kombinasi parameter:", len(nilai_olah.cv_results_["params"]))
    print("Parameter terbaik:", nilai_olah.best_params_)
    print("Skor CV terbaik:", round(nilai_olah.best_score_, 4))
    print("Akurasi test:", round(accuracy_score(bobot_baru, bobot_proses), 4))
    print("Matriks kebingungan:\n", confusion_matrix(bobot_baru, bobot_proses))
    print("Laporan klasifikasi:\n", classification_report(bobot_baru, bobot_proses, zero_division=0))
    print("Lima konfigurasi teratas:\n", nilai_utama[bobot_inti].head().to_string(index=False))
    print("Waktu refit model terbaik:", round(nilai_olah.refit, 2) if isinstance(nilai_olah.refit, float) else "aktif")
    print("Jumlah fold validasi:", tabel_inti.get_n_splits())
    assert len(nilai_olah.cv_results_["params"]) == 12
    assert np.isfinite(nilai_olah.best_score_)
    print("Pencarian parameter selesai.")

if __name__ == "__main__":
    kelas_akhir()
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

import numpy as np
import pandas as pd
# proses data mahasiswa
from sklearn.datasets import make_classification
# evaluasi hasil
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# tampilkan informasi
def fitur_temp():
    fitur_proses, fitur_final = make_classification(n_samples=640, n_features=8, n_informative=5,
                               n_redundant=2, class_sep=1.15, flip_y=0.04,
                               random_state=373)
    skor_baru, uji_mhs, kumpulan_mhs, daftar_temp = train_test_split(
        fitur_proses, fitur_final, test_size=0.22, random_state=373, stratify=fitur_final
    )
    prediksi_temp = Pipeline([
        ("scaler", StandardScaler()),
        ("svc", SVC())
    ])
    angka_final = {
        "svc__kernel": ["linear", "rbf"],
        "svc__C": [0.5, 1.5, 4.0],
        "svc__gamma": ["scale", 0.15]
    }
    latih_akhir = StratifiedKFold(n_splits=5, shuffle=True, random_state=373)
    rekap_akhir = GridSearchCV(prediksi_temp, angka_final, scoring="accuracy",
                          cv=latih_akhir, n_jobs=1, return_train_score=True)
    rekap_akhir.fit(skor_baru, kumpulan_mhs)
    data_inti = rekap_akhir.best_estimator_
    tabel_final = data_inti.predict(uji_mhs)
    info_temp = pd.DataFrame(rekap_akhir.cv_results_).sort_values("rank_test_score")
    info_proses = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
    print("=== CROSS VALIDATION DAN GRID SEARCH ===")
    print("Ukuran train/test:", skor_baru.shape, uji_mhs.shape)
    print("Jumlah kombinasi parameter:", len(rekap_akhir.cv_results_["params"]))
    print("Parameter terbaik:", rekap_akhir.best_params_)
    print("Skor CV terbaik:", round(rekap_akhir.best_score_, 4))
    print("Akurasi test:", round(accuracy_score(daftar_temp, tabel_final), 4))
    print("Matriks kebingungan:\n", confusion_matrix(daftar_temp, tabel_final))
    print("Laporan klasifikasi:\n", classification_report(daftar_temp, tabel_final, zero_division=0))
    print("Lima konfigurasi teratas:\n", info_temp[info_proses].head().to_string(index=False))
    print("Waktu refit model terbaik:", round(rekap_akhir.refit, 2) if isinstance(rekap_akhir.refit, float) else "aktif")
    print("Jumlah fold validasi:", latih_akhir.get_n_splits())
    assert 12 == len(rekap_akhir.cv_results_["params"])
    assert np.isfinite(rekap_akhir.best_score_)
    print("Pencarian parameter selesai.")

if "__main__" == __name__:
    fitur_temp()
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

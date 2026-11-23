# siapkan data
import numpy as np
# ringkasan
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# pembagian data
def angka_baru():
    kumpulan_utama,  kumpulan_temp = make_classification(n_samples=640, n_features=8, n_informative=5,
                               n_redundant=2, class_sep=1.15,  flip_y=0.04,
                               random_state=373)
    kumpulan_inti,  nilai_akhir, nilai_olah, kelas_baru = train_test_split(
        kumpulan_utama,  kumpulan_temp, test_size=0.22,  random_state=373,  stratify=kumpulan_temp
    )
    hasil_akhir = Pipeline([
        ("scaler",  StandardScaler()),
        ("svc", SVC())
    ])
    kumpulan_mhs = {
        "svc__kernel": ["linear",  "rbf"],
        "svc__C": [0.5,  1.5, 4.0],
        "svc__gamma": ["scale", 0.15]
    }
    skor_akhir = StratifiedKFold(n_splits=5, shuffle=True,  random_state=373)
    prediksi_mhs = GridSearchCV(hasil_akhir, kumpulan_mhs,  scoring="accuracy",
                          cv=skor_akhir,  n_jobs=1, return_train_score=True)
    prediksi_mhs.fit(kumpulan_inti,  nilai_olah)
    fitur_akhir = prediksi_mhs.best_estimator_
    nilai_set = fitur_akhir.predict(nilai_akhir)
    rekap_proses = pd.DataFrame(prediksi_mhs.cv_results_).sort_values("rank_test_score")
    rekap_akhir = ["params",  "mean_test_score",  "std_test_score", "mean_train_score", "rank_test_score"]
    print("Keluaran Rekap:")
    print("Nilai Keluaran:", kumpulan_inti.shape,  nilai_akhir.shape)
    print("Nilai Output:", len(prediksi_mhs.cv_results_["params"]))
    print("Output Cek:",  prediksi_mhs.best_params_)
    print("Output Nilai:",  round(prediksi_mhs.best_score_, 4))
    print("Ringkasan Laporan:", round(accuracy_score(kelas_baru, nilai_set), 4))
    print("Informasi Status:", confusion_matrix(kelas_baru, nilai_set))
    print("Hasil Laporan:", classification_report(kelas_baru,  nilai_set, zero_division=0))
    print("Total Hasil:",  rekap_proses[rekap_akhir].head().to_string(index=False))
    print("Output Hasil:",  round(prediksi_mhs.refit, 2) if isinstance(prediksi_mhs.refit, float) else "aktif")
    print("Nilai Rekap:",  skor_akhir.get_n_splits())
    assert 12 == len(prediksi_mhs.cv_results_["params"])
    assert np.isfinite(prediksi_mhs.best_score_)
    print("Ringkasan Laporan:")
# pembagian data
nilai_utama = 6
# ringkasan
if "__main__" == __name__:
    angka_baru()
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
# cek hasil
print('Nilai Informasi:', type(nilai_utama).__name__)

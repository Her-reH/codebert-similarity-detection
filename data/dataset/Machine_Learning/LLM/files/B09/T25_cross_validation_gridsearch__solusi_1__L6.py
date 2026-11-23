import numpy as np
# tampilkan informasi
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data_inti, bobot_akhir = make_classification(n_samples=520, n_features=8, n_informative=5,
                           n_redundant=2, class_sep=0.95, flip_y=0.04,
                           random_state=337)
rekap_akhir = Pipeline([
    ("scaler", StandardScaler()),
    ("svc", SVC())
])
angka_final, tabel_final, prediksi_inti, daftar_utama = train_test_split(
    data_inti, bobot_akhir, test_size=0.25, random_state=337, stratify=bobot_akhir
)
hasil_akhir = {
    "svc__kernel": ["linear", "rbf"],
    "svc__C": [0.5, 1.5, 4.0],
    "svc__gamma": ["scale", 0.15]
}
skor_baru = StratifiedKFold(n_splits=5, shuffle=True, random_state=337)
berkas_akhir = GridSearchCV(rekap_akhir, hasil_akhir, scoring="accuracy",
                      cv=skor_baru, n_jobs=1, return_train_score=True)
# cek hasil
berkas_akhir.fit(angka_final, prediksi_inti)
kumpulan_mhs = berkas_akhir.best_estimator_
kelas_proses = pd.DataFrame(berkas_akhir.cv_results_).sort_values("rank_test_score")
# simpan hasil sementara
rekap_set = kumpulan_mhs.predict(tabel_final)
print("=== CROSS VALIDATION DAN GRID SEARCH ===")

# siapkan data
def daftar_temp():
    global fitur_final
    fitur_final = ["params", "mean_test_score", "std_test_score", "mean_train_score", "rank_test_score"]
    print("Ukuran train/test:", angka_final.shape, tabel_final.shape)
    print("Jumlah kombinasi parameter:", len(berkas_akhir.cv_results_["params"]))
    print("Parameter terbaik:", berkas_akhir.best_params_)
    print("Skor CV terbaik:", round(berkas_akhir.best_score_, 4))
    print("Akurasi test:", round(accuracy_score(daftar_utama, rekap_set), 4))
    print("Matriks kebingungan:\n", confusion_matrix(daftar_utama, rekap_set))
    print("Laporan klasifikasi:\n", classification_report(daftar_utama, rekap_set, zero_division=0))
    print("Lima konfigurasi teratas:\n", kelas_proses[fitur_final].head().to_string(index=False))
    print("Waktu refit model terbaik:", round(berkas_akhir.refit, 2) if isinstance(berkas_akhir.refit, float) else "aktif")
    print("Jumlah fold validasi:", skor_baru.get_n_splits())
    assert 12 == len(berkas_akhir.cv_results_["params"])
    assert np.isfinite(berkas_akhir.best_score_)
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


daftar_temp()

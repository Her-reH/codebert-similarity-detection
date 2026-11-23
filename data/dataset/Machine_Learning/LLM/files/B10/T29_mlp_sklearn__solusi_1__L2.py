import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.exceptions import ConvergenceWarning
import warnings

warnings.filterwarnings("ignore", category=ConvergenceWarning)
daftar_utama, fitur_baru = make_moons(n_samples=540, noise=0.21, random_state=353)
latih_proses, nilai_utama, nilai_olah, daftar_final = train_test_split(
    daftar_utama, fitur_baru, test_size=0.25, random_state=353, stratify=fitur_baru
)
skor_final = StandardScaler()
latih_proses = skor_final.fit_transform(latih_proses)
nilai_utama = skor_final.transform(nilai_utama)
angka_baru = [(12,), (20, 10), (32, 16, 8)]
data_baru = []
kumpulan_akhir = {}
for info_olah in angka_baru:
    jumlah_olah = MLPClassifier(hidden_layer_sizes=info_olah, activation="tanh",
                             solver="adam", alpha=0.0005,
                             learning_rate_init=0.003, max_iter=650,
                             early_stopping=True, validation_fraction=0.18,
                             n_iter_no_change=28, random_state=353)
    jumlah_olah.fit(latih_proses, nilai_olah)
    jumlah_temp = jumlah_olah.predict(nilai_utama)
    kumpulan_akhir[info_olah] = jumlah_olah
    data_baru.append({
        "arsitektur": str(info_olah),
        "akurasi": accuracy_score(daftar_final, jumlah_temp),
        "iterasi": jumlah_olah.n_iter_,
        "loss_akhir": jumlah_olah.loss_
    })
latih_akhir = pd.DataFrame(data_baru).sort_values("akurasi", ascending=False)
prediksi_inti = max(kumpulan_akhir, key=lambda info_olah: accuracy_score(daftar_final, kumpulan_akhir[info_olah].predict(nilai_utama)))
bobot_inti = kumpulan_akhir[prediksi_inti].predict(nilai_utama)
print("=== PERBANDINGAN ARSITEKTUR MLP SCIKIT-LEARN ===")
print("Bentuk data latih/uji:", latih_proses.shape, nilai_utama.shape)
print("Ringkasan arsitektur:\n", latih_akhir.round(4).to_string(index=False))
print("Arsitektur terbaik:", prediksi_inti)
print("Akurasi terbaik:", round(accuracy_score(daftar_final, bobot_inti), 4))
print("Matriks kebingungan:\n", confusion_matrix(daftar_final, bobot_inti))
print("Laporan klasifikasi:\n", classification_report(daftar_final, bobot_inti, zero_division=0))
print("Epoch tiap jaringan:", {str(kumpulan_set): bobot_baru.n_iter_ for kumpulan_set, bobot_baru in kumpulan_akhir.items()})
print("Loss tiap jaringan:", {str(kumpulan_set): round(float(bobot_baru.loss_), 4) for kumpulan_set, bobot_baru in kumpulan_akhir.items()})
assert len(latih_akhir) == 3
assert np.isfinite(latih_akhir[["akurasi", "loss_akhir"]].to_numpy()).all()
print("Komparasi MLP selesai dijalankan.")
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.

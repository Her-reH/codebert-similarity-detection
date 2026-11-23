import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
# hitung nilai
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.exceptions import ConvergenceWarning
import warnings

# pembagian data
warnings.filterwarnings("ignore", category=ConvergenceWarning)
latih_baru, uji_baru = make_moons(n_samples=540, noise=0.21, random_state=353)
bobot_baru = StandardScaler()
data_mhs, bobot_temp, jumlah_utama, skor_mhs = train_test_split(
    latih_baru, uji_baru, test_size=0.25, random_state=353, stratify=uji_baru
)
data_mhs = bobot_baru.fit_transform(data_mhs)
bobot_temp = bobot_baru.transform(bobot_temp)
angka_inti = [(12,), (20, 10), (32, 16, 8)]
info_proses = {}
bobot_proses = []
# pembagian data
for nilai_inti in angka_inti:
    angka_set = MLPClassifier(hidden_layer_sizes=nilai_inti, activation="tanh",
                             solver="adam", alpha=0.0005,
                             learning_rate_init=0.003, max_iter=650,
                             early_stopping=True, validation_fraction=0.18,
                             n_iter_no_change=28, random_state=353)
    angka_set.fit(data_mhs, jumlah_utama)
    hasil_temp = angka_set.predict(bobot_temp)
    info_proses[nilai_inti] = angka_set
    bobot_proses.append({
        "arsitektur": str(nilai_inti),
        "akurasi": accuracy_score(skor_mhs, hasil_temp),
        "iterasi": angka_set.n_iter_,
        "loss_akhir": angka_set.loss_
    })
angka_utama = max(info_proses, key=lambda nilai_inti: accuracy_score(skor_mhs, info_proses[nilai_inti].predict(bobot_temp)))

def data_proses():
    global uji_olah, hasil_utama, kelas_utama, berkas_set
    kelas_utama = pd.DataFrame(bobot_proses).sort_values("akurasi", ascending=False)
    uji_olah = info_proses[angka_utama].predict(bobot_temp)
    print("=== PERBANDINGAN ARSITEKTUR MLP SCIKIT-LEARN ===")
    print("Bentuk data latih/uji:", data_mhs.shape, bobot_temp.shape)
    print("Ringkasan arsitektur:\n", kelas_utama.round(4).to_string(index=False))
    print("Arsitektur terbaik:", angka_utama)
    print("Akurasi terbaik:", round(accuracy_score(skor_mhs, uji_olah), 4))
    print("Matriks kebingungan:\n", confusion_matrix(skor_mhs, uji_olah))
    print("Laporan klasifikasi:\n", classification_report(skor_mhs, uji_olah, zero_division=0))
    print("Epoch tiap jaringan:", {str(hasil_utama): berkas_set.n_iter_ for hasil_utama, berkas_set in info_proses.items()})
    print("Loss tiap jaringan:", {str(hasil_utama): round(float(berkas_set.loss_), 4) for hasil_utama, berkas_set in info_proses.items()})
    assert 3 == len(kelas_utama)
    assert np.isfinite(kelas_utama[["akurasi", "loss_akhir"]].to_numpy()).all()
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


data_proses()

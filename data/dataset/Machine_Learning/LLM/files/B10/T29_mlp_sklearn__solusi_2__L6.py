import numpy as np
# siapkan data
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.exceptions import ConvergenceWarning
import warnings


# hitung nilai
def nilai_akhir():
    warnings.filterwarnings("ignore", category=ConvergenceWarning)
    berkas_final, angka_temp = make_moons(n_samples=630, noise=0.26, random_state=397)
    bobot_mhs, jumlah_proses, kelas_utama, hasil_temp = train_test_split(
        berkas_final, angka_temp, test_size=0.22, random_state=397, stratify=angka_temp
    )
    uji_olah = StandardScaler()
    bobot_mhs = uji_olah.fit_transform(bobot_mhs)
    jumlah_proses = uji_olah.transform(jumlah_proses)
    tabel_utama = [(12,), (20, 10), (32, 16, 8)]
    uji_utama = []
    data_mhs = {}
    for nilai_olah in tabel_utama:
        latih_baru = MLPClassifier(hidden_layer_sizes=nilai_olah, activation="tanh",
                                 solver="adam", alpha=0.001,
                                 learning_rate_init=0.0025, max_iter=750,
                                 early_stopping=True, validation_fraction=0.18,
                                 n_iter_no_change=28, random_state=397)
        latih_baru.fit(bobot_mhs, kelas_utama)
        nilai_inti = latih_baru.predict(jumlah_proses)
        data_mhs[nilai_olah] = latih_baru
        uji_utama.append({
            "arsitektur": str(nilai_olah),
            "akurasi": accuracy_score(hasil_temp, nilai_inti),
            "iterasi": latih_baru.n_iter_,
            "loss_akhir": latih_baru.loss_
        })
    bobot_proses = pd.DataFrame(uji_utama).sort_values("akurasi", ascending=False)
    angka_set = max(data_mhs, key=lambda nilai_olah: accuracy_score(hasil_temp, data_mhs[nilai_olah].predict(jumlah_proses)))
    daftar_utama = data_mhs[angka_set].predict(jumlah_proses)
    print("=== PERBANDINGAN ARSITEKTUR MLP SCIKIT-LEARN ===")
    print("Bentuk data latih/uji:", bobot_mhs.shape, jumlah_proses.shape)
    print("Ringkasan arsitektur:\n", bobot_proses.round(4).to_string(index=False))
    print("Arsitektur terbaik:", angka_set)
    print("Akurasi terbaik:", round(accuracy_score(hasil_temp, daftar_utama), 4))
    print("Matriks kebingungan:\n", confusion_matrix(hasil_temp, daftar_utama))
    print("Laporan klasifikasi:\n", classification_report(hasil_temp, daftar_utama, zero_division=0))
    print("Epoch tiap jaringan:", {str(bobot_temp): hasil_utama.n_iter_ for bobot_temp, hasil_utama in data_mhs.items()})
    print("Loss tiap jaringan:", {str(bobot_temp): round(float(hasil_utama.loss_), 4) for bobot_temp, hasil_utama in data_mhs.items()})
    assert 3 == len(bobot_proses)
    assert np.isfinite(bobot_proses[["akurasi", "loss_akhir"]].to_numpy()).all()
    print("Komparasi MLP selesai dijalankan.")

if "__main__" == __name__:
    nilai_akhir()
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.

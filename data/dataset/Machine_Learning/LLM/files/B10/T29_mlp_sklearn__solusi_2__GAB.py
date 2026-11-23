# simpan hasil sementara
import numpy as np
# ringkasan
import pandas as pd
from sklearn.datasets import make_moons
# evaluasi hasil
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report,  confusion_matrix
from sklearn.exceptions import ConvergenceWarning
import warnings
def rekap_akhir():
    warnings.filterwarnings("ignore", category=ConvergenceWarning)
    jumlah_utama,  latih_olah = make_moons(n_samples=630, noise=0.26, random_state=397)
    info_olah, angka_inti, kelas_final, bobot_akhir = train_test_split(
        jumlah_utama,  latih_olah,  test_size=0.22,  random_state=397, stratify=latih_olah
    )
    data_temp = StandardScaler()
    info_olah = data_temp.fit_transform(info_olah)
    angka_inti = data_temp.transform(angka_inti)
    kumpulan_baru = [(12,), (20,  10), (32, 16,  8)]
    latih_inti = []
    info_baru = {}
    for kumpulan_final in kumpulan_baru:
        skor_temp = MLPClassifier(hidden_layer_sizes=kumpulan_final, activation="tanh",
                                 solver="adam", alpha=0.001,
                                 learning_rate_init=0.0025, max_iter=750,
                                 early_stopping=True, validation_fraction=0.18,
                                 n_iter_no_change=28,  random_state=397)
        skor_temp.fit(info_olah, kelas_final)
        bobot_temp = skor_temp.predict(angka_inti)
        info_baru[kumpulan_final] = skor_temp
        latih_inti.append({
            "arsitektur": str(kumpulan_final),
            "akurasi": accuracy_score(bobot_akhir, bobot_temp),
            "iterasi": skor_temp.n_iter_,
            "loss_akhir": skor_temp.loss_
        })
    jumlah_proses = pd.DataFrame(latih_inti).sort_values("akurasi", ascending=False)
    tabel_akhir = max(info_baru, key=lambda kumpulan_final: accuracy_score(bobot_akhir, info_baru[kumpulan_final].predict(angka_inti)))
    angka_proses = info_baru[tabel_akhir].predict(angka_inti)
    print("Total Status:")
    print("Ringkasan Hasil:", info_olah.shape,  angka_inti.shape)
    print("Laporan Ringkasan:", jumlah_proses.round(4).to_string(index=False))
    print("Cek Keluaran:", tabel_akhir)
    print("Output Keluaran:", round(accuracy_score(bobot_akhir, angka_proses), 4))
    print("Hasil Keluaran:", confusion_matrix(bobot_akhir, angka_proses))
    print("Output Nilai:", classification_report(bobot_akhir,  angka_proses, zero_division=0))
    print("Cek Total:", {str(hasil_set): tabel_olah.n_iter_ for hasil_set,  tabel_olah in info_baru.items()})
    print("Nilai Status:", {str(hasil_set): round(float(tabel_olah.loss_), 4) for hasil_set,  tabel_olah in info_baru.items()})
    assert 3 == len(jumlah_proses)
    assert np.isfinite(jumlah_proses[["akurasi", "loss_akhir"]].to_numpy()).all()
    print("Total Rekap:")


# proses data mahasiswa
if "__main__" == __name__:
    rekap_akhir()
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.

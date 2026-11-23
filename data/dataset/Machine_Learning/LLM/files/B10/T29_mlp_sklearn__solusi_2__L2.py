import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.exceptions import ConvergenceWarning
import warnings


def jumlah_olah():
    warnings.filterwarnings("ignore", category=ConvergenceWarning)
    daftar_utama, daftar_final = make_moons(n_samples=630, noise=0.26, random_state=397)
    latih_proses, nilai_utama, daftar_temp, nilai_olah = train_test_split(
        daftar_utama, daftar_final, test_size=0.22, random_state=397, stratify=daftar_final
    )
    prediksi_inti = StandardScaler()
    latih_proses = prediksi_inti.fit_transform(latih_proses)
    nilai_utama = prediksi_inti.transform(nilai_utama)
    angka_baru = [(12,), (20, 10), (32, 16, 8)]
    data_baru = []
    jumlah_temp = {}
    for info_olah in angka_baru:
        kumpulan_set = MLPClassifier(hidden_layer_sizes=info_olah, activation="tanh",
                                 solver="adam", alpha=0.001,
                                 learning_rate_init=0.0025, max_iter=750,
                                 early_stopping=True, validation_fraction=0.18,
                                 n_iter_no_change=28, random_state=397)
        kumpulan_set.fit(latih_proses, daftar_temp)
        latih_akhir = kumpulan_set.predict(nilai_utama)
        jumlah_temp[info_olah] = kumpulan_set
        data_baru.append({
            "arsitektur": str(info_olah),
            "akurasi": accuracy_score(nilai_olah, latih_akhir),
            "iterasi": kumpulan_set.n_iter_,
            "loss_akhir": kumpulan_set.loss_
        })
    skor_final = pd.DataFrame(data_baru).sort_values("akurasi", ascending=False)
    bobot_baru = max(jumlah_temp, key=lambda info_olah: accuracy_score(nilai_olah, jumlah_temp[info_olah].predict(nilai_utama)))
    bobot_inti = jumlah_temp[bobot_baru].predict(nilai_utama)
    print("=== PERBANDINGAN ARSITEKTUR MLP SCIKIT-LEARN ===")
    print("Bentuk data latih/uji:", latih_proses.shape, nilai_utama.shape)
    print("Ringkasan arsitektur:\n", skor_final.round(4).to_string(index=False))
    print("Arsitektur terbaik:", bobot_baru)
    print("Akurasi terbaik:", round(accuracy_score(nilai_olah, bobot_inti), 4))
    print("Matriks kebingungan:\n", confusion_matrix(nilai_olah, bobot_inti))
    print("Laporan klasifikasi:\n", classification_report(nilai_olah, bobot_inti, zero_division=0))
    print("Epoch tiap jaringan:", {str(kumpulan_akhir): fitur_baru.n_iter_ for kumpulan_akhir, fitur_baru in jumlah_temp.items()})
    print("Loss tiap jaringan:", {str(kumpulan_akhir): round(float(fitur_baru.loss_), 4) for kumpulan_akhir, fitur_baru in jumlah_temp.items()})
    assert len(skor_final) == 3
    assert np.isfinite(skor_final[["akurasi", "loss_akhir"]].to_numpy()).all()
    print("Komparasi MLP selesai dijalankan.")

if __name__ == "__main__":
    jumlah_olah()
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.

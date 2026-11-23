import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.exceptions import ConvergenceWarning
import warnings


def susun_08():
    warnings.filterwarnings("ignore", category=ConvergenceWarning)
    susun_01, susun_17 = make_moons(n_samples=630, noise=0.26, random_state=397)
    susun_03, susun_02, susun_19, susun_18 = train_test_split(
        susun_01, susun_17, test_size=0.22, random_state=397, stratify=susun_17
    )
    susun_14 = StandardScaler()
    susun_03 = susun_14.fit_transform(susun_03)
    susun_02 = susun_14.transform(susun_02)
    susun_04 = [(12,), (20, 10), (32, 16, 8)]
    susun_06 = []
    susun_11 = {}
    for susun_05 in susun_04:
        susun_09 = MLPClassifier(hidden_layer_sizes=susun_05, activation="tanh",
                                 solver="adam", alpha=0.001,
                                 learning_rate_init=0.0025, max_iter=750,
                                 early_stopping=True, validation_fraction=0.18,
                                 n_iter_no_change=28, random_state=397)
        susun_09.fit(susun_03, susun_19)
        susun_12 = susun_09.predict(susun_02)
        susun_11[susun_05] = susun_09
        susun_06.append({
            "arsitektur": str(susun_05),
            "akurasi": accuracy_score(susun_18, susun_12),
            "iterasi": susun_09.n_iter_,
            "loss_akhir": susun_09.loss_
        })
    susun_13 = pd.DataFrame(susun_06).sort_values("akurasi", ascending=False)
    susun_15 = max(susun_11, key=lambda susun_05: accuracy_score(susun_18, susun_11[susun_05].predict(susun_02)))
    susun_07 = susun_11[susun_15].predict(susun_02)
    print("=== EVALUASI VARIASI LAPIS TERSEMBUNYI ===")
    print("Bentuk data latih/uji:", susun_03.shape, susun_02.shape)
    print("Ringkasan arsitektur:\n", susun_13.round(4).to_string(index=False))
    print("Arsitektur terbaik:", susun_15)
    print("Akurasi terbaik:", round(accuracy_score(susun_18, susun_07), 4))
    print("Matriks kebingungan:\n", confusion_matrix(susun_18, susun_07))
    print("Laporan klasifikasi:\n", classification_report(susun_18, susun_07, zero_division=0))
    print("Epoch tiap jaringan:", {str(susun_10): susun_16.n_iter_ for susun_10, susun_16 in susun_11.items()})
    print("Loss tiap jaringan:", {str(susun_10): round(float(susun_16.loss_), 4) for susun_10, susun_16 in susun_11.items()})
    assert len(susun_13) == 3
    assert np.isfinite(susun_13[["akurasi", "loss_akhir"]].to_numpy()).all()
    print("Komparasi MLP selesai dijalankan.")

if __name__ == "__main__":
    susun_08()
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.
# StandardScaler dipasang berdasarkan data latih saja.
# Beberapa ukuran hidden layer dibandingkan pada pembagian data yang sama.
# Early stopping menghentikan pelatihan ketika skor validasi tidak membaik.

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
olah_01, olah_16 = make_moons(n_samples=540, noise=0.21, random_state=353)
olah_03, olah_02, olah_18, olah_17 = train_test_split(
    olah_01, olah_16, test_size=0.25, random_state=353, stratify=olah_16
)
olah_13 = StandardScaler()
olah_03 = olah_13.fit_transform(olah_03)
olah_02 = olah_13.transform(olah_02)
olah_04 = [(12,), (20, 10), (32, 16, 8)]
olah_06 = []
olah_10 = {}
for olah_05 in olah_04:
    olah_08 = MLPClassifier(hidden_layer_sizes=olah_05, activation="tanh",
                             solver="adam", alpha=0.0005,
                             learning_rate_init=0.003, max_iter=650,
                             early_stopping=True, validation_fraction=0.18,
                             n_iter_no_change=28, random_state=353)
    olah_08.fit(olah_03, olah_18)
    olah_11 = olah_08.predict(olah_02)
    olah_10[olah_05] = olah_08
    olah_06.append({
        "arsitektur": str(olah_05),
        "akurasi": accuracy_score(olah_17, olah_11),
        "iterasi": olah_08.n_iter_,
        "loss_akhir": olah_08.loss_
    })
olah_12 = pd.DataFrame(olah_06).sort_values("akurasi", ascending=False)
olah_14 = max(olah_10, key=lambda olah_05: accuracy_score(olah_17, olah_10[olah_05].predict(olah_02)))
olah_07 = olah_10[olah_14].predict(olah_02)
print("=== EVALUASI VARIASI LAPIS TERSEMBUNYI ===")
print("Bentuk data latih/uji:", olah_03.shape, olah_02.shape)
print("Ringkasan arsitektur:\n", olah_12.round(4).to_string(index=False))
print("Arsitektur terbaik:", olah_14)
print("Akurasi terbaik:", round(accuracy_score(olah_17, olah_07), 4))
print("Matriks kebingungan:\n", confusion_matrix(olah_17, olah_07))
print("Laporan klasifikasi:\n", classification_report(olah_17, olah_07, zero_division=0))
print("Epoch tiap jaringan:", {str(olah_09): olah_15.n_iter_ for olah_09, olah_15 in olah_10.items()})
print("Loss tiap jaringan:", {str(olah_09): round(float(olah_15.loss_), 4) for olah_09, olah_15 in olah_10.items()})
assert len(olah_12) == 3
assert np.isfinite(olah_12[["akurasi", "loss_akhir"]].to_numpy()).all()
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

from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
import numpy as np
from sklearn.metrics import classification_report
from sklearn.datasets import make_moons
import pandas as pd
from sklearn.model_selection import train_test_split
import warnings
from sklearn.exceptions import ConvergenceWarning
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier

warnings.filterwarnings("ignore", category=ConvergenceWarning)
X, y = make_moons(n_samples=540, noise=0.21, random_state=353)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=353, stratify=y
)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
arsitektur = [(12,), (20, 10), (32, 16, 8)]
X_test = scaler.transform(X_test)
model_simpan = {}
catatan = []
for bentuk in arsitektur:
    jaringan = MLPClassifier(hidden_layer_sizes=bentuk, activation="tanh",
                             solver="adam", alpha=0.0005,
                             learning_rate_init=0.003, max_iter=650,
                             early_stopping=True, validation_fraction=0.18,
                             n_iter_no_change=28, random_state=353)
    jaringan.fit(X_train, y_train)
    prediksi = jaringan.predict(X_test)
    model_simpan[bentuk] = jaringan
    catatan.append({
        "arsitektur": str(bentuk),
        "akurasi": accuracy_score(y_test, prediksi),
        "iterasi": jaringan.n_iter_,
        "loss_akhir": jaringan.loss_
    })
rekap = pd.DataFrame(catatan).sort_values("akurasi", ascending=False)
terpilih = max(model_simpan, key=lambda bentuk: accuracy_score(y_test, model_simpan[bentuk].predict(X_test)))
print("=== PERBANDINGAN ARSITEKTUR MLP SCIKIT-LEARN ===")
hasil_akhir = model_simpan[terpilih].predict(X_test)
print("Bentuk data latih/uji:", X_train.shape, X_test.shape)
print("Ringkasan arsitektur:\n", rekap.round(4).to_string(index=False))
print("Arsitektur terbaik:", terpilih)
print("Akurasi terbaik:", round(accuracy_score(y_test, hasil_akhir), 4))
print("Matriks kebingungan:\n", confusion_matrix(y_test, hasil_akhir))
print("Laporan klasifikasi:\n", classification_report(y_test, hasil_akhir, zero_division=0))
print("Epoch tiap jaringan:", {str(k): v.n_iter_ for k, v in model_simpan.items()})
print("Loss tiap jaringan:", {str(k): round(float(v.loss_), 4) for k, v in model_simpan.items()})
assert 3 == len(rekap)
assert np.isfinite(rekap[["akurasi", "loss_akhir"]].to_numpy()).all()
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

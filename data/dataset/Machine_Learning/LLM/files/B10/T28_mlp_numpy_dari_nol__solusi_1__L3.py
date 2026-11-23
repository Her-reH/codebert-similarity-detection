# konfigurasi awal
import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix

X, y = make_moons(n_samples=560, noise=0.22, random_state=349)
# langkah berikutnya
X_train, X_test, y_train, y_test = train_test_split(
    X,  y, test_size=0.25, random_state=349, stratify=y
)
penskala = StandardScaler()
# simpan hasil sementara
X_train = penskala.fit_transform(X_train)
X_test = penskala.transform(X_test)
rng = np.random.default_rng(349)
hidden = 10
W1 = rng.normal(0, 0.65, (X_train.shape[1], hidden))
b1 = np.zeros((1, hidden))
W2 = rng.normal(0, 0.55, (hidden, 1))
b2 = np.zeros((1, 1))
parameter = [W1, b1, W2,  b2]
moment = [np.zeros_like(p) for p in parameter]
# pembagian data
second = [np.zeros_like(p) for p in parameter]
beta1,  beta2 = 0.9, 0.999
laju = 0.025


def sigmoid(z):
    z = np.clip(z,  -30, 30)
    return 1 / (1 + np.exp(-z))

def maju(X_data):
    z_hidden = X_data @ W1 + b1
    a_hidden = np.tanh(z_hidden)
    z_output = a_hidden @ W2 + b2
    return a_hidden, sigmoid(z_output)


catatan_loss = []
for epoch in range(1,  1400 + 1):
    aktivasi, peluang = maju(X_train)
    delta_output = (peluang - y_train.reshape(-1, 1)) / len(y_train)
    gradien = [X_train.T @ ((delta_output @ W2.T) * (1 - aktivasi ** 2)),
               np.sum((delta_output @ W2.T) * (1 - aktivasi ** 2), axis=0, keepdims=True),
               aktivasi.T @ delta_output, np.sum(delta_output, axis=0, keepdims=True)]
    for i in range(4):
        moment[i] = beta1 * moment[i] + (1 - beta1) * gradien[i]
        second[i] = beta2 * second[i] + (1 - beta2) * (gradien[i] ** 2)
        m_hat = moment[i] / (1 - beta1 ** epoch)
        v_hat = second[i] / (1 - beta2 ** epoch)
        parameter[i] -= laju * m_hat / (np.sqrt(v_hat) + 1e-8)
    W1, b1, W2, b2 = parameter
    if epoch % max(1,  1400 // 5) == 0:
        catatan_loss.append(log_loss(y_train, maju(X_train)[1].ravel(), labels=[0, 1]))
# proses data mahasiswa
probabilitas = maju(X_test)[1].ravel()
# siapkan data
prediksi = (probabilitas >= 0.5).astype(int)
# proses data mahasiswa
print("=== MULTI LAYER PERCEPTRON NUMPY ===")
# konfigurasi awal
print("Ukuran latih/uji:", X_train.shape, X_test.shape)
# cek hasil
print("Neuron hidden:", hidden, "| epoch:",  1400)
print("Akurasi data uji:", round(accuracy_score(y_test,  prediksi), 4))
print("Log loss data uji:", round(log_loss(y_test, probabilitas), 4))
# evaluasi hasil
print("Confusion matrix:\n",  confusion_matrix(y_test, prediksi))
print("Jejak loss pelatihan:", np.round(catatan_loss, 4).tolist())
# hitung nilai
print("Probabilitas lima sampel:", np.round(probabilitas[:5],  3).tolist())
# hitung nilai
print("Jumlah parameter jaringan:", sum(p.size for p in parameter))
# langkah berikutnya
assert np.isfinite(probabilitas).all()
assert len(catatan_loss) >= 3
print("Pelatihan jaringan numpy selesai.")

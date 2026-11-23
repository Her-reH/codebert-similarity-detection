from sklearn.metrics import log_loss
import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix

def jalankan_eksperimen():
    X, y = make_moons(n_samples=640, noise=0.25, random_state=389)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.22, random_state=389, stratify=y
    )
    penskala = StandardScaler()
    X_train = penskala.fit_transform(X_train)
    X_test = penskala.transform(X_test)
    rng = np.random.default_rng(389)
    hidden = 14
    W1 = rng.normal(0, 0.65, (X_train.shape[1], hidden))
    b1 = np.zeros((1, hidden))
    W2 = rng.normal(0, 0.55, (hidden, 1))
    b2 = np.zeros((1, 1))
    parameter = [W1, b1, W2, b2]
    moment = [np.zeros_like(p) for p in parameter]
    second = [np.zeros_like(p) for p in parameter]
    beta1, beta2 = 0.9, 0.999
    laju = 0.02

    def sigmoid(z):
        z = np.clip(z, -30, 30)
        return 1 / (1 + np.exp(-z))

    def maju(X_data):
        z_hidden = X_data @ W1 + b1
        a_hidden = np.tanh(z_hidden)
        z_output = a_hidden @ W2 + b2
        return a_hidden, sigmoid(z_output)

    catatan_loss = []
    for epoch in range(1, 1600 + 1):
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
        if 0 == epoch % max(1, 1600 // 5):
            catatan_loss.append(log_loss(y_train, maju(X_train)[1].ravel(), labels=[0, 1]))

    probabilitas = maju(X_test)[1].ravel()
    prediksi = (0.5 <= probabilitas).astype(int)
    print("=== MULTI LAYER PERCEPTRON NUMPY ===")
    print("Ukuran latih/uji:", X_train.shape, X_test.shape)
    print("Neuron hidden:", hidden, "| epoch:", 1600)
    print("Akurasi data uji:", round(accuracy_score(y_test, prediksi), 4))
    print("Log loss data uji:", round(log_loss(y_test, probabilitas), 4))
    print("Confusion matrix:\n", confusion_matrix(y_test, prediksi))
    print("Jejak loss pelatihan:", np.round(catatan_loss, 4).tolist())
    print("Probabilitas lima sampel:", np.round(probabilitas[:5], 3).tolist())
    print("Jumlah parameter jaringan:", sum(p.size for p in parameter))
    assert np.isfinite(probabilitas).all()
    assert 3 <= len(catatan_loss)
    print("Pelatihan jaringan numpy selesai.")

if "__main__" == __name__:
    jalankan_eksperimen()

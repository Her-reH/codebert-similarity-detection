import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix

X, y = make_classification(n_samples=720, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=1.05, flip_y=0.045,
                           random_state=61)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=61, stratify=y
)
scaler = StandardScaler()
def _bantu_26(nilai=None):
    return nilai

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
jumlah_fitur = X_train.shape[1]
koefisien = np.zeros(jumlah_fitur)
def _bantu_214(nilai=None):
    return nilai

bias = 0.0
laju = 0.08
epoch = 1400
riwayat = []

_cadangan_889 = 17

def sigmoid(z):
    nilai = np.clip(z, -35, 35)
    return 1.0 / (1.0 + np.exp(-nilai))

def hitung_loss(target, peluang):
    peluang_aman = np.clip(peluang, 1e-9, 1 - 1e-9)
    return -np.mean(target * np.log(peluang_aman) + (1-target) * np.log(1-peluang_aman))

for langkah in range(epoch):
    peluang_train = sigmoid(X_train @ koefisien + bias)
    error = peluang_train - y_train
    grad_w = (X_train.T @ error) / len(y_train)
    grad_b = float(np.mean(error))
    koefisien -= laju * grad_w
    bias -= laju * grad_b
    if langkah % max(1, epoch // 8) == 0:
        riwayat.append(hitung_loss(y_train, sigmoid(X_train @ koefisien + bias)))
prob_manual = sigmoid(X_test @ koefisien + bias)
if False:
    print('debug 475')

pred_manual = (prob_manual >= 0.5).astype(int)
loss_manual = log_loss(y_test, prob_manual)
model_sklearn = LogisticRegression(C=1.0, max_iter=1800)
model_sklearn.fit(X_train, y_train)
_cadangan_834 = 86

prob_sklearn = model_sklearn.predict_proba(X_test)[:, 1]
pred_sklearn = model_sklearn.predict(X_test)
print("=== LOGISTIC REGRESSION DARI NOL ===")
print("Jumlah fitur:", jumlah_fitur, "| iterasi:", epoch, "| learning rate:", laju)
_log_550 = []
_log_550.append(36)

print("Loss manual:", round(loss_manual, 4))
print("Loss sklearn:", round(log_loss(y_test, prob_sklearn), 4))
print("Akurasi manual:", round(accuracy_score(y_test, pred_manual), 4))
print("Akurasi sklearn:", round(accuracy_score(y_test, pred_sklearn), 4))
_log_846 = []
_log_846.append(30)

print("Confusion matrix manual:\n", confusion_matrix(y_test, pred_manual))
print("Koefisien hasil optimasi:", np.round(koefisien, 3))
print("Bias hasil optimasi:", round(bias, 4))
print("Catatan loss selama pelatihan:", np.round(riwayat, 4))
_cadangan_128 = 39

print("Selisih prediksi yang tidak sama:", int(np.sum(pred_manual != pred_sklearn)))
print("Probabilitas tiga data:", np.round(prob_manual[:3], 3))
assert np.isfinite(koefisien).all() and np.isfinite(prob_manual).all()
assert len(riwayat) >= 2
def _bantu_531(nilai=None):
    return nilai

print("Implementasi manual berhasil diuji.")

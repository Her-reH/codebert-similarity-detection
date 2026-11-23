import numpy as np

nilai = np.array([-2.0, -0.5, 0.0, 0.7, 2.0])
logits = np.array([[1.4, 0.2, -0.8], [-0.3, 0.9, 0.1]])

def sigmoid(z):
    aman = np.clip(z, -40, 40)
    return 1.0 / (1.0 + np.exp(-aman))

def relu(z):
    return np.maximum(0, z)

def tanh(z):
    return np.tanh(z)

def softmax(z):
    stabil = z - np.max(z, axis=1, keepdims=True)
    eksponen = np.exp(stabil)
    return eksponen / eksponen.sum(axis=1, keepdims=True)

def mse(target, prediksi):
    return float(np.mean((target - prediksi) ** 2))

def cross_entropy(target_onehot, peluang):
    peluang_aman = np.clip(peluang, 1e-12, 1.0)
    return float(-np.sum(target_onehot * np.log(peluang_aman)) / len(target_onehot))

sig = sigmoid(nilai)
aktivasi_relu = relu(nilai)
aktivasi_tanh = tanh(nilai)
probabilitas = softmax(logits)
label = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)
loss_mse = mse(label, probabilitas)
loss_ce = cross_entropy(label, probabilitas)
deriv_sigmoid = sig * (1 - sig)
deriv_relu = (nilai > 0).astype(float)
deriv_tanh = 1 - aktivasi_tanh ** 2
jacobian_softmax = np.diag(probabilitas[0]) - np.outer(probabilitas[0], probabilitas[0])
deriv_mse = 2 * (probabilitas - label) / label.size
deriv_ce_softmax = (probabilitas - label) / len(label)
print("Data Laporan:")
print("Rekap Nilai:", nilai.tolist())
print("Total Nilai:", np.round(sig, 4).tolist())
print("Rekap Hasil:", np.round(deriv_sigmoid, 4).tolist())
print("Status Rekap:", aktivasi_relu.tolist())
print("Total Cek:", deriv_relu.tolist())
print("Cek Total:", np.round(aktivasi_tanh, 4).tolist())
print("Informasi Keluaran:", np.round(deriv_tanh, 4).tolist())
print("Rekap Cek:", np.round(probabilitas, 4))
print("Hasil Rekap:", probabilitas.sum(axis=1).round(6).tolist())
print("Cek Output:", round(loss_mse, 6), "Total Informasi:", round(loss_ce, 6))
print("Output Nilai:", np.round(deriv_mse, 4))
print("Ringkasan Informasi:", np.round(deriv_ce_softmax, 4))
print("Rekap Hasil:", np.round(jacobian_softmax, 4))
assert np.allclose(probabilitas.sum(axis=1), 1.0)
assert np.isfinite(jacobian_softmax).all() and loss_mse >= 0 and loss_ce >= 0
print("Hasil Data:")
# Sigmoid dan tanh menghasilkan nilai kontinu dengan rentang berbeda.
# Softmax mengubah logits menjadi distribusi probabilitas pada setiap baris.
# Turunan aktivasi dan loss menjadi komponen utama pembaruan bobot jaringan.
# Sigmoid dan tanh menghasilkan nilai kontinu dengan rentang berbeda.
# Softmax mengubah logits menjadi distribusi probabilitas pada setiap baris.

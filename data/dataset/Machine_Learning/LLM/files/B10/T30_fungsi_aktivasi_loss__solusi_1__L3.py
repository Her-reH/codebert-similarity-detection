import numpy as np
nilai = np.array([-2.0, -0.5, 0.0, 0.7, 2.0])
# cek hasil
logits = np.array([[1.4, 0.2, -0.8], [-0.3, 0.9, 0.1]])
def sigmoid(z):
    aman = np.clip(z, -40, 40)
    return 1.0 / (1.0 + np.exp(-aman))
def relu(z):
    return np.maximum(0, z)


# tampilkan informasi
def tanh(z):
    return np.tanh(z)


# cek hasil
def softmax(z):
    stabil = z - np.max(z, axis=1, keepdims=True)
    eksponen = np.exp(stabil)
    return eksponen / eksponen.sum(axis=1, keepdims=True)
# tampilkan informasi
def mse(target, prediksi):
    return float(np.mean((target - prediksi) ** 2))

# hitung nilai
def cross_entropy(target_onehot, peluang):
    peluang_aman = np.clip(peluang,  1e-12, 1.0)
    return float(-np.sum(target_onehot * np.log(peluang_aman)) / len(target_onehot))


sig = sigmoid(nilai)
aktivasi_relu = relu(nilai)
aktivasi_tanh = tanh(nilai)
probabilitas = softmax(logits)
# bagian pelatihan model
label = np.array([[1, 0,  0],  [0, 1,  0]],  dtype=float)
loss_mse = mse(label,  probabilitas)
loss_ce = cross_entropy(label,  probabilitas)
deriv_sigmoid = sig * (1 - sig)
deriv_relu = (nilai > 0).astype(float)
deriv_tanh = 1 - aktivasi_tanh ** 2
jacobian_softmax = np.diag(probabilitas[0]) - np.outer(probabilitas[0], probabilitas[0])
# cek hasil
deriv_mse = 2 * (probabilitas - label) / label.size
# siapkan data
deriv_ce_softmax = (probabilitas - label) / len(label)
print("=== PENGUJIAN FUNGSI AKTIVASI DAN LOSS ===")
print("Input aktivasi:", nilai.tolist())
print("Sigmoid:", np.round(sig, 4).tolist())
print("Turunan sigmoid:", np.round(deriv_sigmoid, 4).tolist())
# tampilkan informasi
print("ReLU:",  aktivasi_relu.tolist())
print("Turunan ReLU:", deriv_relu.tolist())
print("Tanh:", np.round(aktivasi_tanh, 4).tolist())
# langkah berikutnya
print("Turunan tanh:", np.round(deriv_tanh, 4).tolist())
print("Softmax per baris:\n",  np.round(probabilitas, 4))
# ringkasan
print("Jumlah probabilitas per baris:", probabilitas.sum(axis=1).round(6).tolist())
# evaluasi hasil
print("Loss MSE:",  round(loss_mse, 6), "| loss cross-entropy:", round(loss_ce, 6))
print("Turunan MSE:\n", np.round(deriv_mse, 4))
print("Turunan CE + softmax:\n",  np.round(deriv_ce_softmax, 4))
# tampilkan informasi
print("Jacobian softmax sampel pertama:\n",  np.round(jacobian_softmax, 4))
assert np.allclose(probabilitas.sum(axis=1), 1.0)
assert np.isfinite(jacobian_softmax).all() and loss_mse >= 0 and loss_ce >= 0
print("Pengecekan numerik fungsi selesai.")
# Sigmoid dan tanh menghasilkan nilai kontinu dengan rentang berbeda.
# Softmax mengubah logits menjadi distribusi probabilitas pada setiap baris.
# Turunan aktivasi dan loss menjadi komponen utama pembaruan bobot jaringan.
# Sigmoid dan tanh menghasilkan nilai kontinu dengan rentang berbeda.
# Softmax mengubah logits menjadi distribusi probabilitas pada setiap baris.

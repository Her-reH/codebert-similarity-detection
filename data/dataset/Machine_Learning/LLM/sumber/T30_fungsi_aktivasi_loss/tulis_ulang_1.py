import numpy as np

olah_17 = np.array([-2.0, -0.5, 0.0, 0.7, 2.0])
olah_13 = np.array([[1.4, 0.2, -0.8], [-0.3, 0.9, 0.1]])

def olah_24(olah_29):
    olah_03 = np.clip(olah_29, -40, 40)
    return 1.0 / (1.0 + np.exp(-olah_03))

def olah_22(olah_29):
    return np.maximum(0, olah_29)

def tanh(olah_29):
    return np.tanh(olah_29)

def olah_25(olah_29):
    olah_26 = olah_29 - np.max(olah_29, axis=1, keepdims=True)
    olah_10 = np.exp(olah_26)
    return olah_10 / olah_10.sum(axis=1, keepdims=True)

def olah_16(olah_27, olah_20):
    return float(np.mean((olah_27 - olah_20) ** 2))

def olah_04(olah_28, olah_18):
    olah_19 = np.clip(olah_18, 1e-12, 1.0)
    return float(-np.sum(olah_28 * np.log(olah_19)) / len(olah_28))

olah_23 = olah_24(olah_17)
olah_01 = olah_22(olah_17)
olah_02 = tanh(olah_17)
olah_21 = olah_25(olah_13)
olah_12 = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)
olah_15 = olah_16(olah_12, olah_21)
olah_14 = olah_04(olah_12, olah_21)
olah_08 = olah_23 * (1 - olah_23)
olah_07 = (olah_17 > 0).astype(float)
olah_09 = 1 - olah_02 ** 2
olah_11 = np.diag(olah_21[0]) - np.outer(olah_21[0], olah_21[0])
olah_06 = 2 * (olah_21 - olah_12) / olah_12.size
olah_05 = (olah_21 - olah_12) / len(olah_12)
print("=== UJI AKTIVASI SERTA FUNGSI KERUGIAN ===")
print("Input aktivasi:", olah_17.tolist())
print("Sigmoid:", np.round(olah_23, 4).tolist())
print("Turunan sigmoid:", np.round(olah_08, 4).tolist())
print("ReLU:", olah_01.tolist())
print("Turunan ReLU:", olah_07.tolist())
print("Tanh:", np.round(olah_02, 4).tolist())
print("Turunan tanh:", np.round(olah_09, 4).tolist())
print("Softmax per baris:\n", np.round(olah_21, 4))
print("Jumlah probabilitas per baris:", olah_21.sum(axis=1).round(6).tolist())
print("Loss MSE:", round(olah_15, 6), "| loss cross-entropy:", round(olah_14, 6))
print("Turunan MSE:\n", np.round(olah_06, 4))
print("Turunan CE + softmax:\n", np.round(olah_05, 4))
print("Jacobian softmax sampel pertama:\n", np.round(olah_11, 4))
assert np.allclose(olah_21.sum(axis=1), 1.0)
assert np.isfinite(olah_11).all() and olah_15 >= 0 and olah_14 >= 0
print("Pengecekan numerik fungsi selesai.")
# Rangkaian pengujian menggunakan vektor masukan yang bervariasi.
# Rangkaian pengujian menggunakan vektor masukan yang bervariasi.
# Rangkaian pengujian menggunakan vektor masukan yang bervariasi.
# Rangkaian pengujian menggunakan vektor masukan yang bervariasi.
# Rangkaian pengujian menggunakan vektor masukan yang bervariasi.

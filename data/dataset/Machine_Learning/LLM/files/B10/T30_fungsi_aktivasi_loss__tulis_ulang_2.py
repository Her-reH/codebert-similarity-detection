import numpy as np


def susun_12():
    susun_18 = np.array([-1.8, -0.2, 0.4, 1.1, 2.3])
    susun_14 = np.array([[0.8, 0.1, -0.6], [-0.5, 1.2, 0.3]])

    def susun_25(susun_30):
        susun_03 = np.clip(susun_30, -40, 40)
        return 1.0 / (1.0 + np.exp(-susun_03))

    def susun_23(susun_30):
        return np.maximum(0, susun_30)

    def tanh(susun_30):
        return np.tanh(susun_30)

    def susun_26(susun_30):
        susun_27 = susun_30 - np.max(susun_30, axis=1, keepdims=True)
        susun_10 = np.exp(susun_27)
        return susun_10 / susun_10.sum(axis=1, keepdims=True)

    def susun_17(susun_28, susun_21):
        return float(np.mean((susun_28 - susun_21) ** 2))

    def susun_04(susun_29, susun_19):
        susun_20 = np.clip(susun_19, 1e-12, 1.0)
        return float(-np.sum(susun_29 * np.log(susun_20)) / len(susun_29))

    susun_24 = susun_25(susun_18)
    susun_01 = susun_23(susun_18)
    susun_02 = tanh(susun_18)
    susun_22 = susun_26(susun_14)
    susun_13 = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)
    susun_16 = susun_17(susun_13, susun_22)
    susun_15 = susun_04(susun_13, susun_22)
    susun_08 = susun_24 * (1 - susun_24)
    susun_07 = (susun_18 > 0).astype(float)
    susun_09 = 1 - susun_02 ** 2
    susun_11 = np.diag(susun_22[0]) - np.outer(susun_22[0], susun_22[0])
    susun_06 = 2 * (susun_22 - susun_13) / susun_13.size
    susun_05 = (susun_22 - susun_13) / len(susun_13)
    print("=== UJI AKTIVASI SERTA FUNGSI KERUGIAN ===")
    print("Input aktivasi:", susun_18.tolist())
    print("Sigmoid:", np.round(susun_24, 4).tolist())
    print("Turunan sigmoid:", np.round(susun_08, 4).tolist())
    print("ReLU:", susun_01.tolist())
    print("Turunan ReLU:", susun_07.tolist())
    print("Tanh:", np.round(susun_02, 4).tolist())
    print("Turunan tanh:", np.round(susun_09, 4).tolist())
    print("Softmax per baris:\n", np.round(susun_22, 4))
    print("Jumlah probabilitas per baris:", susun_22.sum(axis=1).round(6).tolist())
    print("Loss MSE:", round(susun_16, 6), "| loss cross-entropy:", round(susun_15, 6))
    print("Turunan MSE:\n", np.round(susun_06, 4))
    print("Turunan CE + softmax:\n", np.round(susun_05, 4))
    print("Jacobian softmax sampel pertama:\n", np.round(susun_11, 4))
    assert np.allclose(susun_22.sum(axis=1), 1.0)
    assert np.isfinite(susun_11).all() and susun_16 >= 0 and susun_15 >= 0
    print("Pengecekan numerik fungsi selesai.")

if __name__ == "__main__":
    susun_12()

import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix


def susun_19():
    susun_03, susun_34 = make_moons(n_samples=640, noise=0.25, random_state=389)
    susun_06, susun_05, susun_36, susun_35 = train_test_split(
        susun_03, susun_34, test_size=0.22, random_state=389, stratify=susun_34
    )
    susun_27 = StandardScaler()
    susun_06 = susun_27.fit_transform(susun_06)
    susun_05 = susun_27.transform(susun_05)
    susun_30 = np.random.default_rng(389)
    susun_17 = 14
    susun_01 = susun_30.normal(0, 0.65, (susun_06.shape[1], susun_17))
    susun_09 = np.zeros((1, susun_17))
    susun_02 = susun_30.normal(0, 0.55, (susun_17, 1))
    susun_10 = np.zeros((1, 1))
    susun_25 = [susun_01, susun_09, susun_02, susun_10]
    susun_23 = [np.zeros_like(susun_24) for susun_24 in susun_25]
    susun_31 = [np.zeros_like(susun_24) for susun_24 in susun_25]
    susun_11, susun_12 = 0.9, 0.999
    susun_20 = 0.02

    def susun_32(susun_37):
        susun_37 = np.clip(susun_37, -30, 30)
        return 1 / (1 + np.exp(-susun_37))

    def susun_22(susun_04):
        susun_38 = susun_04 @ susun_01 + susun_09
        susun_07 = np.tanh(susun_38)
        susun_39 = susun_07 @ susun_02 + susun_10
        return susun_07, susun_32(susun_39)

    susun_13 = []
    for susun_15 in range(1, 1600 + 1):
        susun_08, susun_26 = susun_22(susun_06)
        susun_14 = (susun_26 - susun_36.reshape(-1, 1)) / len(susun_36)
        susun_16 = [susun_06.T @ ((susun_14 @ susun_02.T) * (1 - susun_08 ** 2)),
                   np.sum((susun_14 @ susun_02.T) * (1 - susun_08 ** 2), axis=0, keepdims=True),
                   susun_08.T @ susun_14, np.sum(susun_14, axis=0, keepdims=True)]
        for susun_18 in range(4):
            susun_23[susun_18] = susun_11 * susun_23[susun_18] + (1 - susun_11) * susun_16[susun_18]
            susun_31[susun_18] = susun_12 * susun_31[susun_18] + (1 - susun_12) * (susun_16[susun_18] ** 2)
            susun_21 = susun_23[susun_18] / (1 - susun_11 ** susun_15)
            susun_33 = susun_31[susun_18] / (1 - susun_12 ** susun_15)
            susun_25[susun_18] -= susun_20 * susun_21 / (np.sqrt(susun_33) + 1e-8)
        susun_01, susun_09, susun_02, susun_10 = susun_25
        if susun_15 % max(1, 1600 // 5) == 0:
            susun_13.append(log_loss(susun_36, susun_22(susun_06)[1].ravel(), labels=[0, 1]))

    susun_29 = susun_22(susun_05)[1].ravel()
    susun_28 = (susun_29 >= 0.5).astype(int)
    print("=== JARINGAN SARAF MANUAL BERBASIS ARRAY ===")
    print("Ukuran latih/uji:", susun_06.shape, susun_05.shape)
    print("Neuron hidden:", susun_17, "| epoch:", 1600)
    print("Akurasi data uji:", round(accuracy_score(susun_35, susun_28), 4))
    print("Log loss data uji:", round(log_loss(susun_35, susun_29), 4))
    print("Confusion matrix:\n", confusion_matrix(susun_35, susun_28))
    print("Jejak loss pelatihan:", np.round(susun_13, 4).tolist())
    print("Probabilitas lima sampel:", np.round(susun_29[:5], 3).tolist())
    print("Jumlah parameter jaringan:", sum(susun_24.size for susun_24 in susun_25))
    assert np.isfinite(susun_29).all()
    assert len(susun_13) >= 3
    print("Pelatihan jaringan numpy selesai.")

if __name__ == "__main__":
    susun_19()

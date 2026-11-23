import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix

olah_03, olah_33 = make_moons(n_samples=560, noise=0.22, random_state=349)
olah_06, olah_05, olah_35, olah_34 = train_test_split(
    olah_03, olah_33, test_size=0.25, random_state=349, stratify=olah_33
)
olah_26 = StandardScaler()
olah_06 = olah_26.fit_transform(olah_06)
olah_05 = olah_26.transform(olah_05)
olah_29 = np.random.default_rng(349)
olah_17 = 10
olah_01 = olah_29.normal(0, 0.65, (olah_06.shape[1], olah_17))
olah_09 = np.zeros((1, olah_17))
olah_02 = olah_29.normal(0, 0.55, (olah_17, 1))
olah_10 = np.zeros((1, 1))
olah_24 = [olah_01, olah_09, olah_02, olah_10]
olah_22 = [np.zeros_like(olah_23) for olah_23 in olah_24]
olah_30 = [np.zeros_like(olah_23) for olah_23 in olah_24]
olah_11, olah_12 = 0.9, 0.999
olah_19 = 0.025

def olah_31(olah_36):
    olah_36 = np.clip(olah_36, -30, 30)
    return 1 / (1 + np.exp(-olah_36))

def olah_21(olah_04):
    olah_37 = olah_04 @ olah_01 + olah_09
    olah_07 = np.tanh(olah_37)
    olah_38 = olah_07 @ olah_02 + olah_10
    return olah_07, olah_31(olah_38)

olah_13 = []
for olah_15 in range(1, 1400 + 1):
    olah_08, olah_25 = olah_21(olah_06)
    olah_14 = (olah_25 - olah_35.reshape(-1, 1)) / len(olah_35)
    olah_16 = [olah_06.T @ ((olah_14 @ olah_02.T) * (1 - olah_08 ** 2)),
               np.sum((olah_14 @ olah_02.T) * (1 - olah_08 ** 2), axis=0, keepdims=True),
               olah_08.T @ olah_14, np.sum(olah_14, axis=0, keepdims=True)]
    for olah_18 in range(4):
        olah_22[olah_18] = olah_11 * olah_22[olah_18] + (1 - olah_11) * olah_16[olah_18]
        olah_30[olah_18] = olah_12 * olah_30[olah_18] + (1 - olah_12) * (olah_16[olah_18] ** 2)
        olah_20 = olah_22[olah_18] / (1 - olah_11 ** olah_15)
        olah_32 = olah_30[olah_18] / (1 - olah_12 ** olah_15)
        olah_24[olah_18] -= olah_19 * olah_20 / (np.sqrt(olah_32) + 1e-8)
    olah_01, olah_09, olah_02, olah_10 = olah_24
    if olah_15 % max(1, 1400 // 5) == 0:
        olah_13.append(log_loss(olah_35, olah_21(olah_06)[1].ravel(), labels=[0, 1]))

olah_28 = olah_21(olah_05)[1].ravel()
olah_27 = (olah_28 >= 0.5).astype(int)
print("=== JARINGAN SARAF MANUAL BERBASIS ARRAY ===")
print("Ukuran latih/uji:", olah_06.shape, olah_05.shape)
print("Neuron hidden:", olah_17, "| epoch:", 1400)
print("Akurasi data uji:", round(accuracy_score(olah_34, olah_27), 4))
print("Log loss data uji:", round(log_loss(olah_34, olah_28), 4))
print("Confusion matrix:\n", confusion_matrix(olah_34, olah_27))
print("Jejak loss pelatihan:", np.round(olah_13, 4).tolist())
print("Probabilitas lima sampel:", np.round(olah_28[:5], 3).tolist())
print("Jumlah parameter jaringan:", sum(olah_23.size for olah_23 in olah_24))
assert np.isfinite(olah_28).all()
assert len(olah_13) >= 3
print("Pelatihan jaringan numpy selesai.")

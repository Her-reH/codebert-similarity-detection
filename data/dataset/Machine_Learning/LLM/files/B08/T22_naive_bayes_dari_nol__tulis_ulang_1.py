import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

olah_01, olah_24 = make_classification(n_samples=620, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=0.95, flip_y=0.035,
                           random_state=313)
olah_02, olah_03, olah_25, olah_26 = train_test_split(
    olah_01, olah_24, test_size=0.25, random_state=313, stratify=olah_24
)
olah_20 = StandardScaler()
olah_02 = olah_20.fit_transform(olah_02)
olah_03 = olah_20.transform(olah_03)
olah_10 = np.unique(olah_25)
olah_19 = {}
olah_23 = {}
olah_16 = {}
for olah_11 in olah_10:
    olah_21 = olah_02[olah_25 == olah_11]
    olah_19[olah_11] = olah_21.mean(axis=0)
    olah_23[olah_11] = olah_21.var(axis=0) + 1e-9
    olah_16[olah_11] = len(olah_21) / len(olah_02)

def olah_12(olah_05, olah_11):
    olah_17 = olah_19[olah_11]
    olah_18 = olah_23[olah_11]
    olah_04 = np.log(2 * np.pi * olah_18) + ((olah_05 - olah_17) ** 2 / olah_18)
    return np.log(olah_16[olah_11]) - 0.5 * np.sum(olah_04)

def olah_15(olah_05):
    olah_14 = [olah_12(olah_05, olah_11) for olah_11 in olah_10]
    return olah_10[int(np.argmax(olah_14))]

olah_07 = np.array([olah_15(olah_05) for olah_05 in olah_03])
olah_13 = GaussianNB(var_smoothing=1e-9)
olah_13.fit(olah_02, olah_25)
olah_08 = olah_13.predict(olah_03)
olah_06 = int(np.sum(olah_07 == olah_26))
print("=== PENGUJIAN GAUSSIAN BAYES NUMPY ===")
print("Dimensi matriks latih:", olah_02.shape)
print("Dimensi matriks uji:", olah_03.shape)
print("Peluang awal kelas:", {int(olah_09): round(olah_22, 4) for olah_09, olah_22 in olah_16.items()})
print("Akurasi hitungan manual:", round(accuracy_score(olah_26, olah_07), 4))
print("Akurasi GaussianNB:", round(accuracy_score(olah_26, olah_08), 4))
print("Confusion matrix manual:\n", confusion_matrix(olah_26, olah_07))
print("Laporan manual:\n", classification_report(olah_26, olah_07, zero_division=0))
print("Prediksi manual awal:", olah_07[:10].tolist())
print("Prediksi pustaka awal:", olah_08[:10].tolist())
print("Banyak keputusan berbeda:", int(np.sum(olah_07 != olah_08)))
print("Banyak data tepat klasifikasi:", olah_06, "dari", len(olah_26))
assert olah_07.shape == olah_26.shape
assert np.isfinite(olah_07).all()
print("Perhitungan Gaussian selesai.")
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
# Log probabilitas menghindari perkalian banyak bilangan kecil.
# Standardisasi dikerjakan sebelum parameter Gaussian dihitung.
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
# Log probabilitas menghindari perkalian banyak bilangan kecil.
# Standardisasi dikerjakan sebelum parameter Gaussian dihitung.

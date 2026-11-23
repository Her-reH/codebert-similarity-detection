import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def susun_09():
    susun_01, susun_25 = make_classification(n_samples=710, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.15, flip_y=0.035,
                               random_state=353)
    susun_02, susun_03, susun_26, susun_27 = train_test_split(
        susun_01, susun_25, test_size=0.22, random_state=353, stratify=susun_25
    )
    susun_21 = StandardScaler()
    susun_02 = susun_21.fit_transform(susun_02)
    susun_03 = susun_21.transform(susun_03)
    susun_11 = np.unique(susun_26)
    susun_20 = {}
    susun_24 = {}
    susun_17 = {}
    for susun_12 in susun_11:
        susun_22 = susun_02[susun_26 == susun_12]
        susun_20[susun_12] = susun_22.mean(axis=0)
        susun_24[susun_12] = susun_22.var(axis=0) + 1e-9
        susun_17[susun_12] = len(susun_22) / len(susun_02)

    def susun_13(susun_05, susun_12):
        susun_18 = susun_20[susun_12]
        susun_19 = susun_24[susun_12]
        susun_04 = np.log(2 * np.pi * susun_19) + ((susun_05 - susun_18) ** 2 / susun_19)
        return np.log(susun_17[susun_12]) - 0.5 * np.sum(susun_04)

    def susun_16(susun_05):
        susun_15 = [susun_13(susun_05, susun_12) for susun_12 in susun_11]
        return susun_11[int(np.argmax(susun_15))]

    susun_07 = np.array([susun_16(susun_05) for susun_05 in susun_03])
    susun_14 = GaussianNB(var_smoothing=1e-9)
    susun_14.fit(susun_02, susun_26)
    susun_08 = susun_14.predict(susun_03)
    susun_06 = int(np.sum(susun_07 == susun_27))
    print("=== PENGUJIAN GAUSSIAN BAYES NUMPY ===")
    print("Dimensi matriks latih:", susun_02.shape)
    print("Dimensi matriks uji:", susun_03.shape)
    print("Peluang awal kelas:", {int(susun_10): round(susun_23, 4) for susun_10, susun_23 in susun_17.items()})
    print("Akurasi hitungan manual:", round(accuracy_score(susun_27, susun_07), 4))
    print("Akurasi GaussianNB:", round(accuracy_score(susun_27, susun_08), 4))
    print("Confusion matrix manual:\n", confusion_matrix(susun_27, susun_07))
    print("Laporan manual:\n", classification_report(susun_27, susun_07, zero_division=0))
    print("Prediksi manual awal:", susun_07[:10].tolist())
    print("Prediksi pustaka awal:", susun_08[:10].tolist())
    print("Banyak keputusan berbeda:", int(np.sum(susun_07 != susun_08)))
    print("Banyak data tepat klasifikasi:", susun_06, "dari", len(susun_27))
    assert susun_07.shape == susun_27.shape
    assert np.isfinite(susun_07).all()
    print("Perhitungan Gaussian selesai.")

if __name__ == "__main__":
    susun_09()
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.

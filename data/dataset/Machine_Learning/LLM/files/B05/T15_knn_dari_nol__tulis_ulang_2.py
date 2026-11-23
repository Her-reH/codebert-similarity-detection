import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix


def susun_12():
    susun_01, susun_27 = make_classification(n_samples=680, n_features=6, n_informative=4,
                               n_redundant=1, class_sep=1.2, random_state=107)
    susun_03, susun_02, susun_29, susun_28 = train_test_split(
        susun_01, susun_27, test_size=0.23, random_state=107, stratify=susun_27
    )
    susun_21 = StandardScaler()
    susun_03 = susun_21.fit_transform(susun_03)
    susun_02 = susun_21.transform(susun_02)
    susun_15 = 7

    def susun_13(susun_24, susun_16):
        susun_05 = susun_16 - susun_24
        return np.sqrt(np.sum(susun_05 * susun_05, axis=1))

    def susun_26(susun_18):
        susun_20, susun_14 = np.unique(susun_18, return_counts=True)
        return susun_20[np.argmax(susun_14)]

    def susun_22(susun_24, susun_09, susun_17, susun_23):
        susun_25 = np.argsort(susun_13(susun_24, susun_09))[:susun_23]
        return susun_26(susun_17[susun_25])

    susun_10 = np.array([
        susun_22(susun_04, susun_03, susun_29, susun_15) for susun_04 in susun_02
    ])
    susun_19 = KNeighborsClassifier(n_neighbors=susun_15, weights="uniform", metric="euclidean")
    susun_19.fit(susun_03, susun_29)
    susun_11 = susun_19.predict(susun_02)
    susun_06 = int(np.sum(susun_10 == susun_28))
    susun_07 = int(np.sum(susun_11 == susun_28))
    print("=== KNN NUMPY HASIL IMPLEMENTASI ===")
    print("Ukuran data latih:", susun_03.shape)
    print("Ukuran data tes:", susun_02.shape)
    print("Tetangga yang dipakai:", susun_15)
    print("Akurasi versi numpy:", round(accuracy_score(susun_28, susun_10), 4))
    print("Akurasi sklearn:", round(accuracy_score(susun_28, susun_11), 4))
    print("Confusion matrix manual:\n", confusion_matrix(susun_28, susun_10))
    print("Jumlah prediksi benar manual:", susun_06)
    print("Jumlah prediksi benar sklearn:", susun_07)
    print("Perbedaan keputusan:", int(np.count_nonzero(susun_10 != susun_11)))
    print("Contoh lima label aktual:", susun_28[:5].tolist())
    print("Contoh lima hasil manual:", susun_10[:5].tolist())
    susun_08 = susun_13(susun_02[0], susun_03)
    print("Lima jarak terkecil:", np.round(np.sort(susun_08)[:5], 3))
    assert susun_10.shape == susun_28.shape
    assert set(np.unique(susun_10)).issubset(set(np.unique(susun_29)))
    print("KNN manual selesai dibandingkan.")

if __name__ == "__main__":
    susun_12()
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.

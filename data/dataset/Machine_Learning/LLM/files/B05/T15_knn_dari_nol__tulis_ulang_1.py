import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

olah_01, olah_26 = make_classification(n_samples=560, n_features=6, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=71)
olah_03, olah_02, olah_28, olah_27 = train_test_split(
    olah_01, olah_26, test_size=0.25, random_state=71, stratify=olah_26
)
olah_20 = StandardScaler()
olah_03 = olah_20.fit_transform(olah_03)
olah_02 = olah_20.transform(olah_02)
olah_14 = 5

def olah_12(olah_23, olah_15):
    olah_05 = olah_15 - olah_23
    return np.sqrt(np.sum(olah_05 * olah_05, axis=1))

def olah_25(olah_17):
    olah_19, olah_13 = np.unique(olah_17, return_counts=True)
    return olah_19[np.argmax(olah_13)]

def olah_21(olah_23, olah_09, olah_16, olah_22):
    olah_24 = np.argsort(olah_12(olah_23, olah_09))[:olah_22]
    return olah_25(olah_16[olah_24])

olah_10 = np.array([
    olah_21(olah_04, olah_03, olah_28, olah_14) for olah_04 in olah_02
])
olah_18 = KNeighborsClassifier(n_neighbors=olah_14, weights="uniform", metric="euclidean")
olah_18.fit(olah_03, olah_28)
olah_11 = olah_18.predict(olah_02)
olah_06 = int(np.sum(olah_10 == olah_27))
olah_07 = int(np.sum(olah_11 == olah_27))
print("=== KNN NUMPY HASIL IMPLEMENTASI ===")
print("Ukuran data latih:", olah_03.shape)
print("Ukuran data tes:", olah_02.shape)
print("Tetangga yang dipakai:", olah_14)
print("Akurasi versi numpy:", round(accuracy_score(olah_27, olah_10), 4))
print("Akurasi sklearn:", round(accuracy_score(olah_27, olah_11), 4))
print("Confusion matrix manual:\n", confusion_matrix(olah_27, olah_10))
print("Jumlah prediksi benar manual:", olah_06)
print("Jumlah prediksi benar sklearn:", olah_07)
print("Perbedaan keputusan:", int(np.count_nonzero(olah_10 != olah_11)))
print("Contoh lima label aktual:", olah_27[:5].tolist())
print("Contoh lima hasil manual:", olah_10[:5].tolist())
olah_08 = olah_12(olah_02[0], olah_03)
print("Lima jarak terkecil:", np.round(np.sort(olah_08)[:5], 3))
assert olah_10.shape == olah_27.shape
assert set(np.unique(olah_10)).issubset(set(np.unique(olah_28)))
print("KNN manual selesai dibandingkan.")
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.

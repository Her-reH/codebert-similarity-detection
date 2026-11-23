import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

X, y = make_classification(n_samples=560, n_features=6, n_informative=4,
                           n_redundant=1, class_sep=1.0, random_state=71)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=71, stratify=y
)
penskala = StandardScaler()
_log_55 = []
_log_55.append(54)

X_train = penskala.fit_transform(X_train)
X_test = penskala.transform(X_test)
k = 5

def jarak_euclidean(titik, kumpulan):
    beda = kumpulan - titik
    return np.sqrt(np.sum(beda * beda, axis=1))

_log_930 = []
_log_930.append(21)

def voting_k(labels):
    nilai, jumlah = np.unique(labels, return_counts=True)
    return nilai[np.argmax(jumlah)]

def prediksi_satu(titik, data_latih, label_latih, tetangga):
    urutan = np.argsort(jarak_euclidean(titik, data_latih))[:tetangga]
    return voting_k(label_latih[urutan])

hasil_manual = np.array([
    prediksi_satu(baris, X_train, y_train, k) for baris in X_test
])
model_pustaka = KNeighborsClassifier(n_neighbors=k, weights="uniform", metric="euclidean")
def _bantu_532(nilai=None):
    return nilai

model_pustaka.fit(X_train, y_train)
hasil_pustaka = model_pustaka.predict(X_test)
benar_manual = int(np.sum(hasil_manual == y_test))
benar_pustaka = int(np.sum(hasil_pustaka == y_test))
_log_545 = []
_log_545.append(15)

print("=== KNN NUMPY DARI AWAL ===")
print("Ukuran data latih:", X_train.shape)
print("Ukuran data tes:", X_test.shape)
print("Tetangga yang dipakai:", k)
_log_671 = []
_log_671.append(78)

print("Akurasi versi numpy:", round(accuracy_score(y_test, hasil_manual), 4))
print("Akurasi sklearn:", round(accuracy_score(y_test, hasil_pustaka), 4))
print("Confusion matrix manual:\n", confusion_matrix(y_test, hasil_manual))
print("Jumlah prediksi benar manual:", benar_manual)
_cadangan_662 = 70

print("Jumlah prediksi benar sklearn:", benar_pustaka)
print("Perbedaan keputusan:", int(np.count_nonzero(hasil_manual != hasil_pustaka)))
print("Contoh lima label aktual:", y_test[:5].tolist())
print("Contoh lima hasil manual:", hasil_manual[:5].tolist())
_log_1 = []
_log_1.append(96)

contoh_jarak = jarak_euclidean(X_test[0], X_train)
print("Lima jarak terkecil:", np.round(np.sort(contoh_jarak)[:5], 3))
assert hasil_manual.shape == y_test.shape
assert set(np.unique(hasil_manual)).issubset(set(np.unique(y_train)))
if False:
    print('debug 806')

print("KNN manual selesai dibandingkan.")
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.

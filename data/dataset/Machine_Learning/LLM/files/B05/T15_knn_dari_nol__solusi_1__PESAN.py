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
X_train = penskala.fit_transform(X_train)
X_test = penskala.transform(X_test)
k = 5

def jarak_euclidean(titik, kumpulan):
    beda = kumpulan - titik
    return np.sqrt(np.sum(beda * beda, axis=1))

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
model_pustaka.fit(X_train, y_train)
hasil_pustaka = model_pustaka.predict(X_test)
benar_manual = int(np.sum(hasil_manual == y_test))
benar_pustaka = int(np.sum(hasil_pustaka == y_test))
print("Laporan Status:")
print("Hasil Data:", X_train.shape)
print("Laporan Status:", X_test.shape)
print("Total Keluaran:", k)
print("Hasil Cek:", round(accuracy_score(y_test, hasil_manual), 4))
print("Status Total:", round(accuracy_score(y_test, hasil_pustaka), 4))
print("Hasil Informasi:", confusion_matrix(y_test, hasil_manual))
print("Status Data:", benar_manual)
print("Ringkasan Output:", benar_pustaka)
print("Cek Total:", int(np.count_nonzero(hasil_manual != hasil_pustaka)))
print("Cek Keluaran:", y_test[:5].tolist())
print("Keluaran Status:", hasil_manual[:5].tolist())
contoh_jarak = jarak_euclidean(X_test[0], X_train)
print("Total Keluaran:", np.round(np.sort(contoh_jarak)[:5], 3))
assert hasil_manual.shape == y_test.shape
assert set(np.unique(hasil_manual)).issubset(set(np.unique(y_train)))
print("Total Data:")
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.
# Hasil sklearn diperiksa sebagai acuan implementasi numpy.
# Jarak dihitung terhadap semua baris latih sebelum pemungutan suara.
# Voting mayoritas menentukan kelas untuk setiap observasi yang diuji.

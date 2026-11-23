# Tugas: klasifikasi spesies bunga iris
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)
print("Jumlah data latih:", len(X_train))
print("Jumlah data uji:", len(X_test))

hasil = []
for k in range(1, 16, 2):
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    prediksi = model.predict(X_test)
    akurasi = accuracy_score(y_test, prediksi)
    hasil.append((k, akurasi))
    print(f"k = {k:2d} -> akurasi {akurasi:.3f}")

k_terbaik, akurasi_terbaik = max(hasil, key=lambda item: item[1])
print("k terbaik:", k_terbaik, "dengan akurasi", round(akurasi_terbaik, 3))

model_final = KNeighborsClassifier(n_neighbors=k_terbaik)
model_final.fit(X_train, y_train)
contoh = [[5.1, 3.5, 1.4, 0.2], [6.7, 3.0, 5.2, 2.3]]
for baris, kelas in zip(contoh, model_final.predict(contoh)):
    print(baris, "->", iris.target_names[kelas])

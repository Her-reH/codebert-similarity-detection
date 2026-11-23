# Tugas: klasifikasi spesies bunga iris
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

dataset = load_iris()
fitur = dataset.data
kelas = dataset.target

fitur_latih, fitur_uji, kelas_latih, kelas_uji = train_test_split(fitur, kelas, test_size=0.2, random_state=1)
print("Jumlah data latih:", len(fitur_latih))
print("Jumlah data uji:", len(fitur_uji))

catatan = []
for tetangga in range(1, 16, 2):
    knn = KNeighborsClassifier(n_neighbors=tetangga)
    knn.fit(fitur_latih, kelas_latih)
    tebakan = knn.predict(fitur_uji)
    skor = accuracy_score(kelas_uji, tebakan)
    catatan.append((tetangga, skor))
    print(f"k = {tetangga:2d} -> akurasi {skor:.3f}")

k_best, skor_best = max(catatan, key=lambda item: item[1])
print("k terbaik:", k_best, "dengan akurasi", round(skor_best, 3))

knn_akhir = KNeighborsClassifier(n_neighbors=k_best)
knn_akhir.fit(fitur_latih, kelas_latih)
sampel = [[5.1, 3.5, 1.4, 0.2], [6.7, 3.0, 5.2, 2.3]]
for data_baru, hasil in zip(sampel, knn_akhir.predict(sampel)):
    print(data_baru, "->", dataset.target_names[hasil])

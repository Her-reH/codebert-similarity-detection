
import random
import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

random.seed(31)

jumlah_mahasiswa = 200
daftar_mahasiswa = []

for nomor in range(jumlah_mahasiswa):

    ipk = round(random.uniform(2.0, 4.0), 2)
    hadir = round(random.uniform(50, 100), 1)
    tugas = round(random.uniform(40, 100), 1)
    ujian = round(random.uniform(40, 100), 1)
    proyek = round(random.uniform(40, 100), 1)

    nilai_gabungan = (
        ipk * 17
        + hadir * 0.18
        + tugas * 0.20
        + ujian * 0.25
        + proyek * 0.20
    )

    if nilai_gabungan >= 65 and ipk >= 2.65:
        status = "Lulus"
    else:
        status = "Belum Lulus"

    mahasiswa = {
        "indeks_prestasi": ipk,
        "persentase_hadir": hadir,
        "nilai_tugas": tugas,
        "nilai_ujian": ujian,
        "nilai_proyek": proyek,
        "status_akademik": status
    }

    daftar_mahasiswa.append(mahasiswa)

tabel = pd.DataFrame(daftar_mahasiswa)

print("DATA MAHASISWA")
print(tabel.head(10))

print("\nInformasi dataset:")
print(tabel.info())

print("\nStatistik akademik:")
print(tabel.describe())

print("\nDistribusi status:")
print(tabel["status_akademik"].value_counts())

kolom_input = [
    "indeks_prestasi",
    "persentase_hadir",
    "nilai_tugas",
    "nilai_ujian",
    "nilai_proyek"
]

x = tabel[kolom_input]
y = tabel["status_akademik"]

x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.25,
    random_state=31,
    stratify=y
)

pohon = DecisionTreeClassifier(
    criterion="entropy",
    max_depth=4,
    min_samples_split=8,
    min_samples_leaf=3,
    random_state=31
)

pohon.fit(x_train, y_train)

prediksi_status = pohon.predict(x_test)

nilai_akurasi = accuracy_score(y_test, prediksi_status)

print("\nHASIL DECISION TREE")
print("Akurasi:", round(nilai_akurasi * 100, 2), "%")

print("\nLaporan klasifikasi:")
print(classification_report(y_test, prediksi_status))

print("Confusion Matrix:")
print(confusion_matrix(
    y_test,
    prediksi_status,
    labels=["Belum Lulus", "Lulus"]
))

hasil_uji = x_test.copy()

hasil_uji["aktual"] = y_test
hasil_uji["prediksi"] = prediksi_status

hasil_uji["hasil"] = (
    hasil_uji["prediksi"] == hasil_uji["aktual"]
)

print("\nHASIL PREDIKSI")
print(hasil_uji.head(15))

print("\nPrediksi benar:")
print(int(hasil_uji["hasil"].sum()))

print("\nPrediksi salah:")
print(int((~hasil_uji["hasil"]).sum()))

print("\nKedalaman pohon:")
print(pohon.get_depth())

print("\nJumlah daun:")
print(pohon.get_n_leaves())

print("\nJumlah data pelatihan:", len(x_train))
print("Jumlah data pengujian:", len(x_test))

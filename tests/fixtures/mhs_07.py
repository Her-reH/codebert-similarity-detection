
from random import Random
from statistics import mean

import numpy as np

from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

acak = Random(88)

jumlah_orang = 165
baris_data = []

for nomor in range(jumlah_orang):

    prestasi = round(acak.uniform(2.0, 4.0), 2)
    absensi = round(acak.uniform(55, 100), 2)
    pekerjaan = round(acak.uniform(45, 100), 2)
    evaluasi_1 = round(acak.uniform(40, 100), 2)
    evaluasi_2 = round(acak.uniform(40, 100), 2)

    skor = (
        prestasi * 20
        + absensi * 0.15
        + pekerjaan * 0.20
        + evaluasi_1 * 0.20
        + evaluasi_2 * 0.25
    )

    kategori = 1 if (
        skor >= 65 and prestasi >= 2.75
    ) else 0

    baris_data.append([
        prestasi,
        absensi,
        pekerjaan,
        evaluasi_1,
        evaluasi_2,
        kategori
    ])

matriks_data = np.asarray(baris_data, dtype=float)

masukan = matriks_data[:, :5]
keluaran = matriks_data[:, 5].astype(int)

print("JUMLAH DATA")
print(len(matriks_data))

print("\nCONTOH DATA")
print(matriks_data[:8])

print("\nRATA-RATA SETIAP FITUR")
print(np.mean(masukan, axis=0))

x_pelatihan, x_pengujian, y_pelatihan, y_pengujian = train_test_split(
    masukan,
    keluaran,
    test_size=0.2,
    random_state=88,
    stratify=keluaran
)

normalisasi = RobustScaler()

x_pelatihan = normalisasi.fit_transform(x_pelatihan)
x_pengujian = normalisasi.transform(x_pengujian)

tetangga = KNeighborsClassifier(
    n_neighbors=5,
    weights="distance",
    metric="minkowski",
    p=2
)

tetangga.fit(x_pelatihan, y_pelatihan)

hasil_klasifikasi = tetangga.predict(x_pengujian)

akurasi = accuracy_score(
    y_pengujian,
    hasil_klasifikasi
)

print("\nHASIL KLASIFIKASI KNN")
print("Akurasi:", round(akurasi * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_pengujian,
    hasil_klasifikasi,
    zero_division=0
))

print("Confusion Matrix:")
print(confusion_matrix(
    y_pengujian,
    hasil_klasifikasi
))

jumlah_benar = sum(
    aktual == prediksi
    for aktual, prediksi in zip(
        y_pengujian,
        hasil_klasifikasi
    )
)

print("\nJumlah prediksi benar:", jumlah_benar)
print("Jumlah data pengujian:", len(y_pengujian))

rata_ipk = mean(matriks_data[:, 0])

print("Rata-rata IPK:", round(rata_ipk, 2))

print("\nDETAIL HASIL PREDIKSI")

for index in range(min(12, len(x_pengujian))):

    aktual = int(y_pengujian[index])
    prediksi = int(hasil_klasifikasi[index])

    if prediksi == 1:
        status = "Lulus Tepat Waktu"
    else:
        status = "Tidak Lulus Tepat Waktu"

    print(
        f"Data {index + 1}: "
        f"Aktual={aktual}, "
        f"Prediksi={prediksi}, "
        f"Status={status}"
    )

print("\nPROSES SELESAI")

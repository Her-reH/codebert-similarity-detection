
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.svm import SVC

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

np.random.seed(7)

jumlah = 175

nilai_mahasiswa = pd.DataFrame({
    "ipk": np.random.normal(3.1, 0.45, jumlah).clip(2.0, 4.0),
    "presensi": np.random.uniform(58, 100, jumlah),
    "praktik": np.random.uniform(45, 100, jumlah),
    "ujian_tengah": np.random.uniform(40, 100, jumlah),
    "ujian_akhir": np.random.uniform(40, 100, jumlah)
})

nilai_mahasiswa = nilai_mahasiswa.round(2)

print("DATA AKADEMIK")
print(nilai_mahasiswa.sample(8, random_state=7))

nilai_mahasiswa["indeks_akademik"] = (
    nilai_mahasiswa["ipk"] * 19
    + nilai_mahasiswa["presensi"] * 0.17
    + nilai_mahasiswa["praktik"] * 0.21
    + nilai_mahasiswa["ujian_tengah"] * 0.18
    + nilai_mahasiswa["ujian_akhir"] * 0.24
)

nilai_mahasiswa["kelompok"] = np.where(
    (nilai_mahasiswa["indeks_akademik"] >= 65)
    & (nilai_mahasiswa["ipk"] >= 2.70),
    1,
    0
)

print("\nDistribusi kelas:")
print(nilai_mahasiswa["kelompok"].value_counts())

kolom_pengukuran = [
    "ipk",
    "presensi",
    "praktik",
    "ujian_tengah",
    "ujian_akhir"
]

fitur = nilai_mahasiswa.loc[:, kolom_pengukuran]
kelas = nilai_mahasiswa["kelompok"]

x_train, x_test, y_train, y_test = train_test_split(
    fitur,
    kelas,
    test_size=0.22,
    random_state=7,
    stratify=kelas
)

pengubah = MinMaxScaler(feature_range=(0, 1))

x_train_scaled = pengubah.fit_transform(x_train)
x_test_scaled = pengubah.transform(x_test)

mesin_svm = SVC(
    kernel="rbf",
    C=2.0,
    gamma="scale",
    probability=True,
    random_state=7
)

mesin_svm.fit(x_train_scaled, y_train)

hasil_prediksi = mesin_svm.predict(x_test_scaled)

nilai_akurasi = accuracy_score(y_test, hasil_prediksi)

print("\nHASIL PENGUJIAN SVM")
print(f"Akurasi: {nilai_akurasi * 100:.2f}%")

print("\nLaporan evaluasi:")
print(classification_report(y_test, hasil_prediksi))

print("Matriks klasifikasi:")
print(confusion_matrix(y_test, hasil_prediksi))

probabilitas = mesin_svm.predict_proba(x_test_scaled)

laporan = pd.DataFrame({
    "aktual": y_test.to_numpy(),
    "prediksi": hasil_prediksi,
    "probabilitas_tidak_lulus": probabilitas[:, 0],
    "probabilitas_lulus": probabilitas[:, 1]
})

laporan["status"] = laporan["prediksi"].map({
    0: "Tidak Tepat Waktu",
    1: "Tepat Waktu"
})

print("\nHASIL PREDIKSI DAN PROBABILITAS")
print(laporan.head(12))

print("\nRata-rata probabilitas kelulusan:")
print(round(laporan["probabilitas_lulus"].mean(), 4))

print("\nJumlah data pengujian:", len(y_test))
print("Jumlah fitur:", len(kolom_pengukuran))

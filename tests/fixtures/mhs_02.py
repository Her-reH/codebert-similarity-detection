
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

np.random.seed(42)

total_sampel = 180

sumber_data = {
    "ipk": np.round(np.random.uniform(2.2, 4.0, total_sampel), 2),
    "kehadiran": np.round(np.random.uniform(60, 100, total_sampel), 1),
    "tugas": np.round(np.random.uniform(50, 100, total_sampel), 1),
    "uts": np.round(np.random.uniform(45, 100, total_sampel), 1),
    "uas": np.round(np.random.uniform(45, 100, total_sampel), 1)
}

tabel = pd.DataFrame(sumber_data)

skor_akhir = (
    tabel["ipk"] * 20
    + tabel["kehadiran"] * 0.15
    + tabel["tugas"] * 0.20
    + tabel["uts"] * 0.20
    + tabel["uas"] * 0.25
)

tabel["status"] = np.where(
    (skor_akhir >= 65) & (tabel["ipk"] >= 2.75),
    1,
    0
)

print("DATA MAHASISWA")
print(tabel.head(10))

print("\nDistribusi kelulusan:")
print(tabel["status"].value_counts())

kolom_input = [
    "ipk",
    "kehadiran",
    "tugas",
    "uts",
    "uas"
]

masukan = tabel[kolom_input]
target = tabel["status"]

data_latih, data_uji, label_latih, label_uji = train_test_split(
    masukan,
    target,
    test_size=0.2,
    random_state=42,
    stratify=target
)

normalisasi = StandardScaler()

latih_normal = normalisasi.fit_transform(data_latih)
uji_normal = normalisasi.transform(data_uji)

pengklasifikasi = LogisticRegression(
    max_iter=1000,
    random_state=42
)

pengklasifikasi.fit(latih_normal, label_latih)

hasil_tebakan = pengklasifikasi.predict(uji_normal)

nilai_akurasi = accuracy_score(label_uji, hasil_tebakan)

print("\nHASIL EVALUASI")
print("Akurasi:", round(nilai_akurasi * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(label_uji, hasil_tebakan))

matriks_kesalahan = confusion_matrix(label_uji, hasil_tebakan)

print("Confusion Matrix:")
print(matriks_kesalahan)

ringkasan = data_uji.copy()

ringkasan["aktual"] = label_uji
ringkasan["prediksi"] = hasil_tebakan

ringkasan["keterangan"] = np.where(
    ringkasan["prediksi"] == 1,
    "Lulus Tepat Waktu",
    "Tidak Lulus Tepat Waktu"
)

print("\nHASIL PREDIKSI MAHASISWA")
print(ringkasan.head(10))

prediksi_benar = (
    ringkasan["aktual"] == ringkasan["prediksi"]
).sum()

prediksi_salah = len(ringkasan) - prediksi_benar

print("\nPrediksi benar:", prediksi_benar)
print("Prediksi salah:", prediksi_salah)

print("\nRata-rata IPK:")
print(round(tabel["ipk"].mean(), 2))

print("\nRata-rata kehadiran:")
print(round(tabel["kehadiran"].mean(), 2))

print("\nJumlah mahasiswa lulus:")
print(int(tabel["status"].sum()))

print("\nJumlah mahasiswa tidak lulus:")
print(int((tabel["status"] == 0).sum()))

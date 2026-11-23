
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

np.random.seed(42)

jumlah_data = 180

data = {
    "ipk": np.round(np.random.uniform(2.2, 4.0, jumlah_data), 2),
    "kehadiran": np.round(np.random.uniform(60, 100, jumlah_data), 1),
    "tugas": np.round(np.random.uniform(50, 100, jumlah_data), 1),
    "uts": np.round(np.random.uniform(45, 100, jumlah_data), 1),
    "uas": np.round(np.random.uniform(45, 100, jumlah_data), 1)
}

df = pd.DataFrame(data)

nilai_akhir = (
    df["ipk"] * 20
    + df["kehadiran"] * 0.15
    + df["tugas"] * 0.20
    + df["uts"] * 0.20
    + df["uas"] * 0.25
)

df["status"] = np.where(
    (nilai_akhir >= 65) & (df["ipk"] >= 2.75),
    1,
    0
)

print("DATA MAHASISWA")
print(df.head(10))

print("\nDistribusi kelulusan:")
print(df["status"].value_counts())

fitur = [
    "ipk",
    "kehadiran",
    "tugas",
    "uts",
    "uas"
]

X = df[fitur]
y = df["status"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model.fit(X_train_scaled, y_train)

prediksi = model.predict(X_test_scaled)

akurasi = accuracy_score(y_test, prediksi)

print("\nHASIL EVALUASI")
print("Akurasi:", round(akurasi * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, prediksi))

matriks = confusion_matrix(y_test, prediksi)

print("Confusion Matrix:")
print(matriks)

hasil = X_test.copy()

hasil["aktual"] = y_test
hasil["prediksi"] = prediksi

hasil["keterangan"] = np.where(
    hasil["prediksi"] == 1,
    "Lulus Tepat Waktu",
    "Tidak Lulus Tepat Waktu"
)

print("\nHASIL PREDIKSI MAHASISWA")
print(hasil.head(10))

jumlah_benar = (
    hasil["aktual"] == hasil["prediksi"]
).sum()

jumlah_salah = len(hasil) - jumlah_benar

print("\nPrediksi benar:", jumlah_benar)
print("Prediksi salah:", jumlah_salah)

print("\nRata-rata IPK:")
print(round(df["ipk"].mean(), 2))

print("\nRata-rata kehadiran:")
print(round(df["kehadiran"].mean(), 2))

print("\nJumlah mahasiswa lulus:")
print(int(df["status"].sum()))

print("\nJumlah mahasiswa tidak lulus:")
print(int((df["status"] == 0).sum()))

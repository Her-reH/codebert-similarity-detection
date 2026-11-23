
import numpy as np
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

generator = np.random.RandomState(42)
banyak_mahasiswa = 180

mahasiswa = pd.DataFrame(
    np.column_stack([
        generator.uniform(2.2, 4.0, banyak_mahasiswa),
        generator.uniform(60, 100, banyak_mahasiswa),
        generator.uniform(50, 100, banyak_mahasiswa),
        generator.uniform(45, 100, banyak_mahasiswa),
        generator.uniform(45, 100, banyak_mahasiswa)
    ]),
    columns=["ipk", "kehadiran", "tugas", "uts", "uas"]
)

mahasiswa = mahasiswa.round({
    "ipk": 2,
    "kehadiran": 1,
    "tugas": 1,
    "uts": 1,
    "uas": 1
})

mahasiswa["skor"] = mahasiswa.eval(
    "ipk * 20 + kehadiran * 0.15 + tugas * 0.20 + uts * 0.20 + uas * 0.25"
)

mahasiswa["status"] = (
    (mahasiswa["skor"] >= 65)
    & (mahasiswa["ipk"] >= 2.75)
).astype(int)

print("INFORMASI DATA")
print(mahasiswa.info())

print("\nStatistik data:")
print(mahasiswa.describe())

kolom_nilai = ["ipk", "kehadiran", "tugas", "uts", "uas"]

data_fitur = mahasiswa.loc[:, kolom_nilai]
label = mahasiswa.loc[:, "status"]

bagian_latih, bagian_uji, label_latih, label_uji = train_test_split(
    data_fitur,
    label,
    test_size=0.2,
    random_state=42,
    stratify=label
)

standarisasi = StandardScaler()

bagian_latih = standarisasi.fit_transform(bagian_latih)
bagian_uji = standarisasi.transform(bagian_uji)

algoritma = LogisticRegression(
    solver="lbfgs",
    max_iter=1000
)

algoritma.fit(bagian_latih, label_latih)

tebakan = algoritma.predict(bagian_uji)

nilai_akurasi = accuracy_score(label_uji, tebakan)

print("\nEVALUASI MODEL")
print(f"Akurasi model: {nilai_akurasi:.4f}")
print(f"Akurasi persen: {nilai_akurasi * 100:.2f}%")

print("\nLaporan klasifikasi:")
print(classification_report(label_uji, tebakan))

print("Matriks evaluasi:")
print(confusion_matrix(label_uji, tebakan))

rekap = pd.DataFrame({
    "label_asli": label_uji.to_numpy(),
    "hasil_model": tebakan
})

rekap["status_teks"] = rekap["hasil_model"].map({
    0: "Tidak Tepat Waktu",
    1: "Tepat Waktu"
})

rekap["kesesuaian"] = (
    rekap["label_asli"] == rekap["hasil_model"]
)

print("\nHASIL PREDIKSI")
print(rekap.head(15))

print("\nTotal prediksi sesuai:")
print(rekap["kesesuaian"].sum())

print("\nTotal prediksi tidak sesuai:")
print((~rekap["kesesuaian"]).sum())

print("\nDistribusi kelas:")
print(mahasiswa["status"].value_counts())

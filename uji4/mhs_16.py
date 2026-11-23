# Tugas Eksplorasi Data Wine
import pandas as pd
from sklearn.datasets import load_wine

# Memuat dataset
raw = load_wine()
tabel = pd.DataFrame(raw.data, columns=raw.feature_names)
tabel["label"] = raw.target

# Analisis data
tabel["proline_z"] = (tabel["proline"] - tabel["proline"].mean()) / tabel["proline"].std()
print(tabel["proline_z"].describe())
for j in sorted(tabel["label"].unique()):
    print(f"Jumlah kelas: {(j, (tabel["label"] == j).sum())}")
z = (tabel["proline"] - tabel["proline"].mean()) / tabel["proline"].std()
print(f"Jumlah outlier: {(z.abs() > 2.5).sum()}")
print(f"Jumlah baris: {len(tabel)}")
print(f"Jumlah kolom: {len(tabel.columns)}")
for feature in tabel.columns:
    if tabel[feature].isnull().sum() > 0:
        print(feature, tabel[feature].isnull().sum())
print(tabel[["color_intensity", "proline", "nonflavanoid_phenols"]].describe())
print(tabel[["color_intensity", "proline", "nonflavanoid_phenols"]].corr())
print(tabel.head())

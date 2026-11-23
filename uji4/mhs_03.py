# Tugas Eksplorasi Data Wine
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

# Load data wine
dt = load_wine(as_frame=True).frame
dt = dt.rename(columns={"target": "kategori"})

# Analisis data
print(dt.head())
print(dt.describe())
dt["ash_z"] = (dt["ash"] - dt["ash"].mean()) / dt["ash"].std()
print(dt["ash_z"].describe())
print("Missing value: " + str(dt.isna().any().any()))
dt["hue"].hist(bins=10)
plt.title("Distribusi hue")
plt.show()
print("Jumlah baris: " + str(len(dt)))
print("Jumlah kolom: " + str(len(dt.columns)))

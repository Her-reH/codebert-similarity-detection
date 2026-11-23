import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

# Load data wine
tabel = load_wine(as_frame=True).frame
tabel = tabel.rename(columns={"target": "kategori"})

# Analisis data
print(tabel.head())
print(tabel.describe())
tabel["ash_z"] = (tabel["ash"] - tabel["ash"].mean()) / tabel["ash"].std()
print(tabel["ash_z"].describe())
print("Missing value: " + str(tabel.isna().any().any()))
tabel["hue"].hist(bins=10)
plt.title("Distribusi hue")
plt.show()
print("Jumlah baris: " + str(len(tabel)))
print("Jumlah kolom: " + str(len(tabel.columns)))

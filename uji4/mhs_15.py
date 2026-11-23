# Tugas Eksplorasi Data Wine
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

# Load data wine
x_data, data_y = load_wine(return_X_y=True, as_frame=True)
wine_df = x_data.copy()
wine_df["kelas"] = data_y

# Eksplorasi data
print(wine_df.pivot_table(index="kelas", values="malic_acid", aggfunc="mean"))
for j in sorted(wine_df["kelas"].unique()):
    print(f"Jumlah kelas: {(j, (wine_df["kelas"] == j).sum())}")
wine_df["hue"].hist(bins=15)
plt.title("Distribusi hue")
plt.show()
for nama_kolom in ["hue", "alcohol"]:
    print(nama_kolom, round(wine_df[nama_kolom].mean(), 2), round(wine_df[nama_kolom].std(), 2))
print(wine_df.sample(10, random_state=123))
wine_df.info()
z = (wine_df["alcohol"] - wine_df["alcohol"].mean()) / wine_df["alcohol"].std()
print(f"Jumlah outlier: {(z.abs() > 3).sum()}")

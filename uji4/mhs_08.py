# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

# Memuat dataset
data = load_wine(as_frame=True).frame
data = data.rename(columns={"target": "kategori"})

# Eksplorasi data
data.info()
for feature in data.columns:
    if data[feature].isnull().sum() > 0:
        print(feature, data[feature].isnull().sum())
print(data[["color_intensity", "malic_acid", "total_phenols"]].describe())
for n in sorted(data["kategori"].unique()):
    print("Jumlah kelas: " + str((n, (data["kategori"] == n).sum())))
print(data.groupby("kategori").mean())
korelasi = data.corr()["kategori"].drop("kategori").abs().sort_values(ascending=False)
print(korelasi.head(3))
data["malic_acid_z"] = (data["malic_acid"] - data["malic_acid"].mean()) / data["malic_acid"].std()
print(data["malic_acid_z"].describe())

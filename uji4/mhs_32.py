# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

xs, outputs = load_wine(return_X_y=True, as_frame=True)
wine_df = xs.copy()
wine_df["kategori"] = outputs
wine_df["proanthocyanins_z"] = (wine_df["proanthocyanins"] - wine_df["proanthocyanins"].mean()) / wine_df["proanthocyanins"].std()
print(wine_df["proanthocyanins_z"].describe())
korelasi = wine_df.corr()["kategori"].sort_values(ascending=False)
print(korelasi)
print(wine_df.describe())
print(wine_df["kategori"].value_counts())
print(wine_df.groupby("kategori")[["proline", "proanthocyanins"]].mean())
print(wine_df.head())
print("Missing value: " + str(wine_df.isna().any().any()))
print("Jumlah baris: " + str(len(wine_df)))
print("Jumlah kolom: " + str(len(wine_df.columns)))

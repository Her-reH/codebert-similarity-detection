from sklearn.datasets import load_wine

dt = load_wine(as_frame=True).frame
dt = dt.rename(columns={"target": "label"})
print(f"Jumlah baris: {len(dt)}")
print(f"Jumlah kolom: {len(dt.columns)}")
print(dt.head(7))
print(f"Missing value: {dt.isna().any().any()}")
print(dt.describe())
print(dt.groupby("label").size())
korelasi = dt.corr()["label"].drop("label").abs().sort_values(ascending=False)
print(korelasi.head(3))
z = (dt["malic_acid"] - dt["malic_acid"].mean()) / dt["malic_acid"].std()
print(f"Banyak outlier: {(z.abs() > 2).sum()}")

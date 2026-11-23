# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

raw_df = load_wine(as_frame=True).frame
raw_df = raw_df.rename(columns={"target": "label"})
print(f"Jumlah baris: {len(raw_df)}")
print(f"Jumlah kolom: {len(raw_df.columns)}")
print(raw_df.head(7))
print(f"Missing value: {raw_df.isna().any().any()}")
print(raw_df.describe())
print(raw_df.groupby("label").size())
print(raw_df.groupby("label")[["hue", "malic_acid"]].mean())
z = (raw_df["malic_acid"] - raw_df["malic_acid"].mean()) / raw_df["malic_acid"].std()
print(f"Banyak outlier: {(z.abs() > 2).sum()}")
raw_df["flavanoids_norm"] = (raw_df["flavanoids"] - raw_df["flavanoids"].min()) / (raw_df["flavanoids"].max() - raw_df["flavanoids"].min())
print(raw_df["flavanoids_norm"].head())

import pandas as pd
from sklearn.datasets import load_wine

dataset_raw = load_wine()
wine_df = pd.DataFrame(dataset_raw.data, columns=dataset_raw.feature_names)
wine_df["target"] = dataset_raw.target
print("Jumlah baris:", len(wine_df))
print("Jumlah kolom:", len(wine_df.columns))
print(wine_df.describe())
print(wine_df[["proline", "total_phenols", "color_intensity"]].corr())
wine_df["color_intensity_norm"] = (wine_df["color_intensity"] - wine_df["color_intensity"].min()) / (wine_df["color_intensity"].max() - wine_df["color_intensity"].min())
print(wine_df["color_intensity_norm"].head())
for n in sorted(wine_df["target"].unique()):
    print("Jumlah kelas:", (n, (wine_df["target"] == n).sum()))
print(wine_df.groupby("target")[["proline", "total_phenols"]].mean())

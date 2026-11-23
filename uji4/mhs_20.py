# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

# Load data wine
features, y_data = load_wine(return_X_y=True, as_frame=True)
data_df = features.copy()
data_df["label"] = y_data

# Eksplorasi data
print(data_df.groupby("label")[["proanthocyanins", "color_intensity"]].mean())
print(data_df[["proanthocyanins", "color_intensity", "hue"]].corr())
print(data_df.describe())
data_df.info()
print(data_df["label"].value_counts())
z = (data_df["color_intensity"] - data_df["color_intensity"].mean()) / data_df["color_intensity"].std()
print(f"Outlier ditemukan: {(z.abs() > 2.5).sum()}")

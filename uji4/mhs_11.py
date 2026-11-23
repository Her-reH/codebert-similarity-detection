from sklearn.datasets import load_wine

# Memuat dataset
variabel, hasil_asli = load_wine(return_X_y=True, as_frame=True)
df = variabel.copy()
df["label"] = hasil_asli

# Eksplorasi data
df.info()
print(df.describe())
print(df["label"].value_counts())
print(df.groupby("label")[["proanthocyanins", "color_intensity"]].mean())
print(df[["proanthocyanins", "color_intensity", "hue"]].corr())
z = (df["color_intensity"] - df["color_intensity"].mean()) / df["color_intensity"].std()
print(f"Outlier ditemukan: {(z.abs() > 2.5).sum()}")

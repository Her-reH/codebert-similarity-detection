# Tugas Eksplorasi Data Wine
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

# Load data wine
df = load_wine(as_frame=True).frame
df = df.rename(columns={"target": "jenis"})

# Eksplorasi data
print(df[["flavanoids", "color_intensity", "magnesium"]].corr())
print(df.pivot_table(index="jenis", values="magnesium", aggfunc="max"))
print(f"Missing value: {df.isna().any().any()}")
print(df["jenis"].value_counts())
df["color_intensity_z"] = (df["color_intensity"] - df["color_intensity"].mean()) / df["color_intensity"].std()
print(df["color_intensity_z"].describe())
df["flavanoids"].hist(bins=25)
plt.title("Distribusi flavanoids")
plt.show()
print(df.shape)
print(df.head(7))

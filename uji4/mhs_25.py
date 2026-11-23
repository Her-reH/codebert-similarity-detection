# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

df = load_wine(as_frame=True).frame
df = df.rename(columns={"target": "jenis"})
z = (df["total_phenols"] - df["total_phenols"].mean()) / df["total_phenols"].std()
print("Outlier ditemukan:", (z.abs() > 3).sum())
print("Missing value:", df.isna().any().any())
print(df.groupby("jenis").size())
print(df.head(3))
print(df.describe())
print(df.pivot_table(index="jenis", values="proline", aggfunc="median"))

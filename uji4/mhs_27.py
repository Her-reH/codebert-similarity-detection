# Tugas Eksplorasi Data Wine
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

df = load_wine(as_frame=True).frame
df = df.rename(columns={"target": "kelas"})
print(df.sample(8, random_state=123))
print(df["kelas"].value_counts())
korelasi = df.corr()["kelas"].sort_values(ascending=False)
print(korelasi)
df.boxplot(column="flavanoids", by="kelas")
plt.show()
df["flavanoids_z"] = (df["flavanoids"] - df["flavanoids"].mean()) / df["flavanoids"].std()
print(df["flavanoids_z"].describe())
q1 = df["nonflavanoid_phenols"].quantile(0.25)
q3 = df["nonflavanoid_phenols"].quantile(0.75)
iqr = q3 - q1
outlier = df[(df["nonflavanoid_phenols"] < q1 - 1.5 * iqr) | (df["nonflavanoid_phenols"] > q3 + 1.5 * iqr)]
print(f"Jumlah outlier: {len(outlier)}")

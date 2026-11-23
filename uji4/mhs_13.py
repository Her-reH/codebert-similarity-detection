# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

features, data_y = load_wine(return_X_y=True, as_frame=True)
dframe = features.copy()
dframe["target"] = data_y
for n in sorted(dframe["target"].unique()):
    print(f"Jumlah kelas: {(n, (dframe["target"] == n).sum())}")
print(dframe.pivot_table(index="target", values="alcalinity_of_ash", aggfunc="median"))
dframe["nonflavanoid_phenols_z"] = (dframe["nonflavanoid_phenols"] - dframe["nonflavanoid_phenols"].mean()) / dframe["nonflavanoid_phenols"].std()
print(dframe["nonflavanoid_phenols_z"].describe())
dframe.info()
print(dframe.head())
korelasi = dframe.corr()["target"].drop("target").abs().sort_values(ascending=False)
print(korelasi.head(4))

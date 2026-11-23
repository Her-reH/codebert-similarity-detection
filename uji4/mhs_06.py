import pandas as pd
from sklearn.datasets import load_wine

bunch = load_wine()
tbl = pd.DataFrame(bunch.data, columns=bunch.feature_names)
tbl["kelas"] = bunch.target
tbl.info()
print(tbl.head(10))
print(tbl.isnull().sum())
print(tbl[["flavanoids", "magnesium", "ash"]].describe())
print(tbl.groupby("kelas").size())
print(tbl.pivot_table(index="kelas", values="ash", aggfunc="max"))
tbl["ash_norm"] = (tbl["ash"] - tbl["ash"].min()) / (tbl["ash"].max() - tbl["ash"].min())
print(tbl["ash_norm"].head())

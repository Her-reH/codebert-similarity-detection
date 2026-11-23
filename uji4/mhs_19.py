# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

fitur, ys = load_wine(return_X_y=True, as_frame=True)
data_df = fitur.copy()
data_df["target"] = ys

for k in sorted(data_df["target"].unique()):
    print(f"Jumlah kelas: {(k, (data_df["target"] == k).sum())}")
print(data_df.pivot_table(index="target", values="alcalinity_of_ash", aggfunc="median"))
data_df["nonflavanoid_phenols_z"] = (data_df["nonflavanoid_phenols"] - data_df["nonflavanoid_phenols"].mean()) / data_df["nonflavanoid_phenols"].std()
print(data_df["nonflavanoid_phenols_z"].describe())
korelasi = data_df.corr()["target"].drop("target").abs().sort_values(ascending=False)
print(korelasi.head(4))
print(f"Missing value: {data_df.isna().any().any()}")
print(data_df.head(8))

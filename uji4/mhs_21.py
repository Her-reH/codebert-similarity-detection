import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_wine

# Load data wine
raw = load_wine()
dt = pd.DataFrame(raw.data, columns=raw.feature_names)
dt["class_id"] = raw.target

# Eksplorasi data
print(dt.head())
q1 = dt["total_phenols"].quantile(0.25)
q3 = dt["total_phenols"].quantile(0.75)
iqr = q3 - q1
outlier = dt[(dt["total_phenols"] < q1 - 1.5 * iqr) | (dt["total_phenols"] > q3 + 1.5 * iqr)]
print("Outlier ditemukan: {}".format(len(outlier)))
korelasi = dt.corr()["class_id"].drop("class_id").abs().sort_values(ascending=False)
print(korelasi.head(4))
print(dt.groupby("class_id")[["total_phenols", "hue"]].mean())
dt["total_phenols"].hist(bins=10)
plt.title("Distribusi total_phenols")
plt.show()
print("Ada nilai kosong: {}".format(dt.isna().any().any()))
print(dt.describe())

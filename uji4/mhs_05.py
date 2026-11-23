import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_wine

# Load data wine
loaded = load_wine()
data = pd.DataFrame(loaded.data, columns=loaded.feature_names)
data["class_id"] = loaded.target

# Eksplorasi data
print(data.head())
q1 = data["total_phenols"].quantile(0.25)
q3 = data["total_phenols"].quantile(0.75)
iqr = q3 - q1
outlier = data[(data["total_phenols"] < q1 - 1.5 * iqr) | (data["total_phenols"] > q3 + 1.5 * iqr)]
print("Outlier ditemukan: {}".format(len(outlier)))
korelasi = data.corr()["class_id"].drop("class_id").abs().sort_values(ascending=False)
print(korelasi.head(4))
print(data.groupby("class_id")[["total_phenols", "hue"]].mean())
data["total_phenols"].hist(bins=10)
plt.title("Distribusi total_phenols")
plt.show()
print("Ada nilai kosong: {}".format(data.isna().any().any()))
print(data.describe())

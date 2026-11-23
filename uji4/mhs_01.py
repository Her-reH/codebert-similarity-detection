# Tugas Eksplorasi Data Wine
import pandas as pd
from sklearn.datasets import load_wine

# Load data wine
dataset_raw = load_wine()
tbl = pd.DataFrame(dataset_raw.data, columns=dataset_raw.feature_names)
tbl["class_id"] = dataset_raw.target

# Analisis data
print(tbl.head())
q1 = tbl["total_phenols"].quantile(0.25)
q3 = tbl["total_phenols"].quantile(0.75)
iqr = q3 - q1
outlier = tbl[(tbl["total_phenols"] < q1 - 1.5 * iqr) | (tbl["total_phenols"] > q3 + 1.5 * iqr)]
print("Outlier ditemukan: {}".format(len(outlier)))
korelasi = tbl.corr()["class_id"].drop("class_id").abs().sort_values(ascending=False)
print(korelasi.head(4))
tbl.info()
print(tbl.isnull().sum())
print(tbl.groupby("class_id").mean())

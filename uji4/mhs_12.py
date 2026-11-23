# Tugas Eksplorasi Data Wine
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

data_df = load_wine(as_frame=True).frame
data_df = data_df.rename(columns={"target": "kelas"})

print(data_df.sample(8, random_state=123))
print(data_df["kelas"].value_counts())
korelasi = data_df.corr()["kelas"].sort_values(ascending=False)
print(korelasi)
data_df.boxplot(column="flavanoids", by="kelas")
plt.show()
data_df["flavanoids_z"] = (data_df["flavanoids"] - data_df["flavanoids"].mean()) / data_df["flavanoids"].std()
print(data_df["flavanoids_z"].describe())
q1 = data_df["nonflavanoid_phenols"].quantile(0.25)
q3 = data_df["nonflavanoid_phenols"].quantile(0.75)
iqr = q3 - q1
outlier = data_df[(data_df["nonflavanoid_phenols"] < q1 - 1.5 * iqr) | (data_df["nonflavanoid_phenols"] > q3 + 1.5 * iqr)]
print("Jumlah outlier: {}".format(len(outlier)))

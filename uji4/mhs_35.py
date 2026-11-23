# Tugas Eksplorasi Data Wine
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

dataset = load_wine(as_frame=True).frame
dataset = dataset.rename(columns={"target": "jenis"})

z = (dataset["total_phenols"] - dataset["total_phenols"].mean()) / dataset["total_phenols"].std()
print("Outlier ditemukan: {}".format((z.abs() > 3).sum()))
print("Missing value: {}".format(dataset.isna().any().any()))
print(dataset.groupby("jenis").size())
plt.scatter(dataset["alcalinity_of_ash"], dataset["proline"], c=dataset["jenis"])
plt.xlabel("alcalinity_of_ash")
plt.ylabel("proline")
plt.show()
dataset["total_phenols_z"] = (dataset["total_phenols"] - dataset["total_phenols"].mean()) / dataset["total_phenols"].std()
print(dataset["total_phenols_z"].describe())
print(dataset[["alcalinity_of_ash", "total_phenols", "proline"]].corr())

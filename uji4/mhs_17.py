import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

# Load data wine
tbl = load_wine(as_frame=True).frame
tbl = tbl.rename(columns={"target": "label"})

# Eksplorasi data
print(tbl[["total_phenols", "proline", "color_intensity"]].corr())
tbl["proline_z"] = (tbl["proline"] - tbl["proline"].mean()) / tbl["proline"].std()
print(tbl["proline_z"].describe())
z = (tbl["proline"] - tbl["proline"].mean()) / tbl["proline"].std()
print("Jumlah outlier:", (z.abs() > 3).sum())
for i in sorted(tbl["label"].unique()):
    print("Jumlah kelas:", (i, (tbl["label"] == i).sum()))
print(tbl.isnull().sum())
tbl.info()
plt.scatter(tbl["total_phenols"], tbl["color_intensity"], c=tbl["label"])
plt.xlabel("total_phenols")
plt.ylabel("color_intensity")
plt.show()

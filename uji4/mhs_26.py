import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

dt = load_wine(as_frame=True).frame
dt = dt.rename(columns={"target": "class_id"})

print("Missing value:", dt.isna().any().any())
q1 = dt["magnesium"].quantile(0.25)
q3 = dt["magnesium"].quantile(0.75)
iqr = q3 - q1
outlier = dt[(dt["magnesium"] < q1 - 1.5 * iqr) | (dt["magnesium"] > q3 + 1.5 * iqr)]
print("Jumlah outlier:", len(outlier))
print(dt.head())
dt["alcohol_norm"] = (dt["alcohol"] - dt["alcohol"].min()) / (dt["alcohol"].max() - dt["alcohol"].min())
print(dt["alcohol_norm"].head())
plt.scatter(dt["magnesium"], dt["alcohol"], c=dt["class_id"])
plt.xlabel("magnesium")
plt.ylabel("alcohol")
plt.show()
for col in ["magnesium", "proanthocyanins"]:
    print(col, round(dt[col].mean(), 2), round(dt[col].std(), 2))
print("Jumlah baris:", len(dt))
print("Jumlah kolom:", len(dt.columns))
print(dt.groupby("class_id")[["magnesium", "proanthocyanins"]].mean())

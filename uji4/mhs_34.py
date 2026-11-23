# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

X, label = load_wine(return_X_y=True, as_frame=True)
dt = X.copy()
dt["target"] = label

print(dt.isnull().sum())
for kolom in ["color_intensity", "alcalinity_of_ash"]:
    print(kolom, round(dt[kolom].mean(), 2), round(dt[kolom].std(), 2))
dt.info()
dt["alcalinity_of_ash_z"] = (dt["alcalinity_of_ash"] - dt["alcalinity_of_ash"].mean()) / dt["alcalinity_of_ash"].std()
print(dt["alcalinity_of_ash_z"].describe())
print(dt.groupby("target").size())
z = (dt["alcalinity_of_ash"] - dt["alcalinity_of_ash"].mean()) / dt["alcalinity_of_ash"].std()
print("Outlier ditemukan: " + str((z.abs() > 2).sum()))
print(dt[["color_intensity", "alcalinity_of_ash", "proanthocyanins"]].corr())

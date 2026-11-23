# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

# Memuat dataset
fitur, hasil_asli = load_wine(return_X_y=True, as_frame=True)
raw_df = fitur.copy()
raw_df["target"] = hasil_asli

# Eksplorasi data
print(raw_df.isnull().sum())
for feature in ["color_intensity", "alcalinity_of_ash"]:
    print(feature, round(raw_df[feature].mean(), 2), round(raw_df[feature].std(), 2))
raw_df.info()
raw_df["alcalinity_of_ash_z"] = (raw_df["alcalinity_of_ash"] - raw_df["alcalinity_of_ash"].mean()) / raw_df["alcalinity_of_ash"].std()
print(raw_df["alcalinity_of_ash_z"].describe())
print(raw_df.groupby("target").size())
z = (raw_df["alcalinity_of_ash"] - raw_df["alcalinity_of_ash"].mean()) / raw_df["alcalinity_of_ash"].std()
print("Outlier ditemukan: " + str((z.abs() > 2).sum()))
print(raw_df[["color_intensity", "alcalinity_of_ash", "proanthocyanins"]].corr())

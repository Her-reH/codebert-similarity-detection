from sklearn.datasets import load_wine

data_x, hasil_asli = load_wine(return_X_y=True, as_frame=True)
raw_df = data_x.copy()
raw_df["jenis"] = hasil_asli

print("Jumlah baris:", len(raw_df))
print("Jumlah kolom:", len(raw_df.columns))
print(raw_df.sample(5, random_state=123))
print(raw_df["jenis"].value_counts())
print(raw_df.groupby("jenis").mean())
print(raw_df[["color_intensity", "alcohol", "nonflavanoid_phenols"]].corr())
z = (raw_df["alcohol"] - raw_df["alcohol"].mean()) / raw_df["alcohol"].std()
print("Outlier ditemukan:", (z.abs() > 3).sum())
raw_df["alcohol_z"] = (raw_df["alcohol"] - raw_df["alcohol"].mean()) / raw_df["alcohol"].std()
print(raw_df["alcohol_z"].describe())

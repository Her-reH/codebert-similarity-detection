from sklearn.datasets import load_wine

raw_df = load_wine(as_frame=True).frame
raw_df.info()
print(raw_df.head(8))
print("Ada nilai kosong: " + str(raw_df.isna().any().any()))
for feature in ["proline", "nonflavanoid_phenols"]:
    print(feature, round(raw_df[feature].mean(), 2), round(raw_df[feature].std(), 2))
for idx in sorted(raw_df["target"].unique()):
    print("Jumlah kelas: " + str((idx, (raw_df["target"] == idx).sum())))
print(raw_df.pivot_table(index="target", values="color_intensity", aggfunc="max"))
print(raw_df[["proline", "nonflavanoid_phenols", "color_intensity"]].corr())
q1 = raw_df["proline"].quantile(0.25)
q3 = raw_df["proline"].quantile(0.75)
iqr = q3 - q1
outlier = raw_df[(raw_df["proline"] < q1 - 1.5 * iqr) | (raw_df["proline"] > q3 + 1.5 * iqr)]
print("Outlier ditemukan: " + str(len(outlier)))

import matplotlib.pyplot as plt
from sklearn.datasets import load_wine

# Memuat dataset
wine_df = load_wine(as_frame=True).frame
wine_df = wine_df.rename(columns={"target": "jenis"})

# Analisis data
print(wine_df[["flavanoids", "color_intensity", "magnesium"]].corr())
print(wine_df.pivot_table(index="jenis", values="magnesium", aggfunc="max"))
print(f"Missing value: {wine_df.isna().any().any()}")
print(wine_df["jenis"].value_counts())
wine_df["color_intensity_z"] = (wine_df["color_intensity"] - wine_df["color_intensity"].mean()) / wine_df["color_intensity"].std()
print(wine_df["color_intensity_z"].describe())
wine_df["flavanoids"].hist(bins=25)
plt.title("Distribusi flavanoids")
plt.show()

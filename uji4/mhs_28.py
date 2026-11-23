# Tugas Eksplorasi Data Wine
import pandas as pd
from sklearn.datasets import load_wine


def run():
    ds = load_wine()
    dframe = pd.DataFrame(ds.data, columns=ds.feature_names)
    dframe["kategori"] = ds.target

    print(dframe.pivot_table(index="kategori", values="color_intensity", aggfunc="max"))
    print(dframe[["alcalinity_of_ash", "proanthocyanins", "color_intensity"]].corr())
    print("Missing value:", dframe.isna().any().any())
    print(dframe.head())
    for f in ["alcalinity_of_ash", "proanthocyanins"]:
        print(f, round(dframe[f].mean(), 2), round(dframe[f].std(), 2))
    dframe["proanthocyanins_z"] = (dframe["proanthocyanins"] - dframe["proanthocyanins"].mean()) / dframe["proanthocyanins"].std()
    print(dframe["proanthocyanins_z"].describe())


if __name__ == "__main__":
    run()

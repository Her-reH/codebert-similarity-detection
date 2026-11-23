# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine


def utama():
    wine_df = load_wine(as_frame=True).frame
    wine_df = wine_df.rename(columns={"target": "class_id"})

    print(wine_df.shape)
    print(wine_df.head(10))
    print(wine_df.isnull().sum())
    print(wine_df[["nonflavanoid_phenols", "proline", "ash"]].describe())
    print(wine_df["class_id"].value_counts())
    print(wine_df.groupby("class_id").mean())
    korelasi = wine_df.corr()["class_id"].sort_values(ascending=False)
    print(korelasi)
    z = (wine_df["proline"] - wine_df["proline"].mean()) / wine_df["proline"].std()
    print(f"Outlier ditemukan: {(z.abs() > 2.5).sum()}")


if __name__ == "__main__":
    utama()

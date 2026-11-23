# Tugas Eksplorasi Data Wine
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine


def utama():
    X, hasil_asli = load_wine(return_X_y=True, as_frame=True)
    data = X.copy()
    data["target"] = hasil_asli

    data.info()
    print(data.head())
    for col in data.columns:
        if data[col].isnull().sum() > 0:
            print(col, data[col].isnull().sum())
    print(data[["magnesium", "total_phenols", "proanthocyanins"]].describe())
    print(data["target"].value_counts())
    z = (data["total_phenols"] - data["total_phenols"].mean()) / data["total_phenols"].std()
    print("Jumlah outlier: " + str((z.abs() > 3).sum()))
    data.boxplot(column="total_phenols", by="target")
    plt.show()
    data["proanthocyanins_norm"] = (data["proanthocyanins"] - data["proanthocyanins"].min()) / (data["proanthocyanins"].max() - data["proanthocyanins"].min())
    print(data["proanthocyanins_norm"].head())


if __name__ == "__main__":
    utama()

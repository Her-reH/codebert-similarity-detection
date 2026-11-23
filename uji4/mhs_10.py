# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine


def utama():
    raw_df = load_wine(as_frame=True).frame
    raw_df = raw_df.rename(columns={"target": "kategori"})

    raw_df.info()
    for nama_kolom in raw_df.columns:
        if raw_df[nama_kolom].isnull().sum() > 0:
            print(nama_kolom, raw_df[nama_kolom].isnull().sum())
    print(raw_df[["color_intensity", "malic_acid", "total_phenols"]].describe())
    for idx in sorted(raw_df["kategori"].unique()):
        print("Jumlah kelas: " + str((idx, (raw_df["kategori"] == idx).sum())))
    print(raw_df.groupby("kategori").mean())
    korelasi = raw_df.corr()["kategori"].drop("kategori").abs().sort_values(ascending=False)
    print(korelasi.head(3))
    raw_df["malic_acid_z"] = (raw_df["malic_acid"] - raw_df["malic_acid"].mean()) / raw_df["malic_acid"].std()
    print(raw_df["malic_acid_z"].describe())


if __name__ == "__main__":
    utama()

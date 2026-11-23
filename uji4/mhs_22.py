# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

frame = load_wine(as_frame=True).frame
print(frame.groupby("target")[["magnesium", "alcohol"]].mean())
korelasi = frame.corr()["target"].drop("target").abs().sort_values(ascending=False)
print(korelasi.head(5))
print(frame.isnull().sum())
frame["alcohol_z"] = (frame["alcohol"] - frame["alcohol"].mean()) / frame["alcohol"].std()
print(frame["alcohol_z"].describe())
print(frame.groupby("target").size())
print(frame.shape)
for c in ["magnesium", "alcohol"]:
    print(c, round(frame[c].mean(), 2), round(frame[c].std(), 2))
print(frame.head(10))

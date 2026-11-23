# Tugas Eksplorasi Data Wine
from sklearn.datasets import load_wine

frame = load_wine(as_frame=True).frame
frame = frame.rename(columns={"target": "kelas"})
print(frame["kelas"].value_counts())
print(frame.head())
print("Jumlah baris: {}".format(len(frame)))
print("Jumlah kolom: {}".format(len(frame.columns)))
z = (frame["hue"] - frame["hue"].mean()) / frame["hue"].std()
print("Jumlah outlier: {}".format((z.abs() > 2.5).sum()))
print(frame[["alcalinity_of_ash", "hue", "alcohol"]].corr())
print("Ada nilai kosong: {}".format(frame.isna().any().any()))
print(frame.groupby("kelas").mean())

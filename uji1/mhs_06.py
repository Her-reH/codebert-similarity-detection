import pandas as pd
from sklearn.datasets import load_iris
from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split

bunga = load_iris()
tabel = pd.DataFrame(bunga.data, columns=["sepal_p", "sepal_l", "petal_p", "petal_l"])
tabel["kelas"] = bunga.target

print("Ringkasan ukuran per kelas")
print(tabel.groupby("kelas").agg(["min", "max"]).round(1))

latih, uji = train_test_split(tabel, train_size=0.7, random_state=21)
kolom = ["sepal_p", "sepal_l", "petal_p", "petal_l"]

nb = GaussianNB()
nb.fit(latih[kolom], latih["kelas"])
uji = uji.assign(tebakan=nb.predict(uji[kolom]))
uji["cocok"] = uji["kelas"] == uji["tebakan"]

print("Akurasi Naive Bayes:", uji["cocok"].mean().round(3))
print("Akurasi per kelas:")
print(uji.groupby("kelas")["cocok"].mean())
salah = uji[~uji["cocok"]]
print("Jumlah salah tebak:", len(salah))
if not salah.empty:
    print(salah[kolom + ["kelas", "tebakan"]])

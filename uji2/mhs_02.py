import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

np.random.seed(12)
jumlah = 250
df = pd.DataFrame({
    "luas_tanah": np.random.randint(60, 400, jumlah),
    "luas_bangunan": np.random.randint(30, 300, jumlah),
    "jarak_kota": np.random.uniform(1, 25, jumlah).round(1),
    "garasi": np.random.choice([0, 1], jumlah, p=[0.4, 0.6]),
})
df["harga"] = (1.8 * df["luas_tanah"] + 3.1 * df["luas_bangunan"]
               - 9 * df["jarak_kota"] + 60 * df["garasi"]
               + np.random.normal(0, 50, jumlah))

print(df.describe().round(2))
korelasi = df.corr()["harga"].drop("harga").sort_values(ascending=False)
print("Korelasi terhadap harga:\n", korelasi.round(3))

dipakai = korelasi[abs(korelasi) > 0.2].index.tolist()
print("Fitur yang dipakai:", dipakai)

a_train, a_test, b_train, b_test = train_test_split(df[dipakai], df["harga"], test_size=0.25, random_state=12)
lr = LinearRegression().fit(a_train, b_train)
sisa = b_test - lr.predict(a_test)

print("Skor R2 data uji:", round(lr.score(a_test, b_test), 4))
print("Rata-rata residual:", round(sisa.mean(), 3))
print("Residual terbesar:", round(sisa.abs().max(), 2))
print(pd.Series(lr.coef_, index=dipakai).round(3))

# Regresi linear harga rumah dengan pemilihan fitur dari korelasi
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# membuat data rumah sintetis
np.random.seed(12)
total = 250
rumah = pd.DataFrame({
    "luas_tanah": np.random.randint(60, 400, total),
    "luas_bangunan": np.random.randint(30, 300, total),
    "jarak_kota": np.random.uniform(1, 25, total).round(1),
    "garasi": np.random.choice([0, 1], total, p=[0.4, 0.6]),
})
rumah["harga"] = (1.8 * rumah["luas_tanah"] + 3.1 * rumah["luas_bangunan"]
                  - 9 * rumah["jarak_kota"] + 60 * rumah["garasi"]
                  + np.random.normal(0, 50, total))

# statistik dan korelasi
print(rumah.describe().round(2))
kor = rumah.corr()["harga"].drop("harga").sort_values(ascending=False)
print("Korelasi terhadap harga:\n", kor.round(3))

# hanya fitur dengan korelasi cukup kuat
terpilih = kor[abs(kor) > 0.2].index.tolist()
print("Fitur yang dipakai:", terpilih)

x_latih, x_uji, y_latih, y_uji = train_test_split(rumah[terpilih], rumah["harga"], test_size=0.25, random_state=12)
regresi = LinearRegression().fit(x_latih, y_latih)
residu = y_uji - regresi.predict(x_uji)

# evaluasi
print("Skor R2 data uji:", round(regresi.score(x_uji, y_uji), 4))
print("Rata-rata residual:", round(residu.mean(), 3))
print("Residual terbesar:", round(residu.abs().max(), 2))
print(pd.Series(regresi.coef_, index=terpilih).round(3))

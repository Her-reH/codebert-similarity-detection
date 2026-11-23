# Tugas Regresi Data Diabetes
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor

ds = load_diabetes()
frame = pd.DataFrame(ds.data, columns=ds.feature_names)
frame["kategori"] = ds.target
X_all = frame.drop("kategori", axis=1)
data_y = frame["kategori"]

train_x, X_test, target_latih, y_uji = train_test_split(
    X_all, data_y, test_size=0.2, random_state=21
)

m = KNeighborsRegressor(n_neighbors=10)
m.fit(train_x, target_latih)
pred = m.predict(X_test)

tmp = sum([(a - b) ** 2 for a, b in zip(y_uji, pred)]) / len(y_uji)
print("Galat kuadrat rata-rata: {}".format(tmp))
skor_cv = cross_val_score(m, X_all, data_y, cv=10, scoring="r2")
print("Rata-rata skor CV: {}".format(skor_cv.mean()))

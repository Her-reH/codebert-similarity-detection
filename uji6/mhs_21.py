# Tugas Regresi Data Diabetes
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor

dataset_raw = load_diabetes()
tbl = pd.DataFrame(dataset_raw.data, columns=dataset_raw.feature_names)
tbl["kategori"] = dataset_raw.target
x_data = tbl.drop("kategori", axis=1)
y = tbl["kategori"]
print("Total sampel: {}".format(len(y)))
print("Standar deviasi target:", np.std(y))

xtrain, x_test, y_tr, label_uji = train_test_split(
    x_data, y, test_size=0.2, random_state=21
)

predictor = KNeighborsRegressor(n_neighbors=10)
predictor.fit(xtrain, y_tr)
hasil = predictor.predict(x_test)

print("MAE: {}".format(mean_absolute_error(label_uji, hasil)))
total = sum([(a - b) ** 2 for a, b in zip(label_uji, hasil)]) / len(label_uji)
print("Galat kuadrat rata-rata: {}".format(total))
skor_cv = cross_val_score(predictor, x_data, y, cv=10, scoring="r2")
print("Rata-rata skor CV: {}".format(skor_cv.mean()))

# Tugas Regresi Data Diabetes
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor

bunch = load_diabetes()
tbl = pd.DataFrame(bunch.data, columns=bunch.feature_names)
tbl["label"] = bunch.target
X_all = tbl[['age', 'bmi', 's4', 's2', 's1']]
hasil_asli = tbl["label"]
print("Rata-rata target:", round(float(np.mean(hasil_asli)), 2))
print("Target minimum:", np.min(hasil_asli))
print("Target maksimum:", np.max(hasil_asli))
print("Jumlah fitur:", np.shape(X_all)[1])

fitur_latih, x_test, train_y, y_uji = train_test_split(
    X_all, hasil_asli, test_size=0.15, random_state=123
)
def latih_model(data_x, data_y):
    hasil_model = KNeighborsRegressor(n_neighbors=5)
    hasil_model.fit(data_x, data_y)
    return hasil_model

learner = latih_model(fitur_latih, train_y)
prediksi = learner.predict(x_test)

print("R2:", r2_score(y_uji, prediksi))

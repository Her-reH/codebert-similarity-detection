# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

inputs, data_y = load_diabetes(return_X_y=True)

pembagian = train_test_split(inputs, data_y, test_size=0.25, random_state=21)
X_train, X_te, target_latih, label_uji = pembagian

def latih_model(data_x, data_y):
    hasil_model = LinearRegression()
    hasil_model.fit(data_x, data_y)
    return hasil_model

pemodel = latih_model(X_train, target_latih)
tebakan = [pemodel.predict([baris_x])[0] for baris_x in np.asarray(X_te)]
print("MAE: {}".format(mean_absolute_error(label_uji, tebakan)))
total = sum([(a - b) ** 2 for a, b in zip(label_uji, tebakan)]) / len(label_uji)
print("MSE manual: {}".format(total))
for k in range(5):
    print("Aktual:", label_uji[k] if not hasattr(label_uji, "iloc") else label_uji.iloc[k], "Prediksi:", round(float(tebakan[k]), 1))

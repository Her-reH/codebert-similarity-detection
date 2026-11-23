# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

loaded = load_diabetes()
variabel = loaded.data
hasil_asli = loaded.target
print("Rata-rata target: {}".format(round(float(np.mean(hasil_asli)), 2)))
print("Target minimum: {}".format(np.min(hasil_asli)))
print("Target maksimum: {}".format(np.max(hasil_asli)))
print("Standar deviasi target:", np.std(hasil_asli))

fitur_latih, fitur_uji, train_y, y_uji = train_test_split(
    variabel, hasil_asli, test_size=0.15, random_state=0
)

mdl = make_pipeline(StandardScaler(), Lasso(alpha=0.01))
mdl.fit(fitur_latih, train_y)
tebakan = mdl.predict(fitur_uji)

print("MAE: {}".format(mean_absolute_error(y_uji, tebakan)))

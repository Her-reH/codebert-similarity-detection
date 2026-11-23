import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from sklearn.model_selection import cross_val_score

# Memuat dataset
raw = load_diabetes()
atribut = raw.data
outputs = raw.target

# Cek data
print("Rata-rata target: " + str(round(float(np.mean(outputs)), 2)))
print("Target minimum: " + str(np.min(outputs)))
print("Target maksimum: " + str(np.max(outputs)))
print("Standar deviasi target:", np.std(outputs))

# Membagi data latih dan data uji
batas = int(len(outputs) * 0.75)
acak = np.random.RandomState(99).permutation(len(outputs))
train_x, x_uji = np.asarray(atribut)[acak[:batas]], np.asarray(atribut)[acak[batas:]]
y_tr, y_te = np.asarray(outputs)[acak[:batas]], np.asarray(outputs)[acak[batas:]]

# Melatih model
mdl = RandomForestRegressor(n_estimators=50, random_state=11)
mdl.fit(train_x, y_tr)
y_pred = mdl.predict(x_uji)

# Evaluasi hasil
mse = mean_squared_error(y_te, y_pred)
print("MSE: " + str(mse))
print("RMSE: " + str(np.sqrt(mse)))
print("R2: " + str(r2_score(y_te, y_pred)))
skor_cv = cross_val_score(mdl, atribut, outputs, cv=10, scoring="r2")
print("CV mean: " + str(skor_cv.mean()))

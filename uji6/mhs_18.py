# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import cross_val_score

# Ambil dataset kanker
data_asli = load_diabetes()
xs = data_asli.data
y = data_asli.target

# Informasi data
print("Rata-rata target:", round(float(np.mean(y)), 2))
print("Target minimum:", np.min(y))
print("Target maksimum:", np.max(y))
print("Standar deviasi target:", np.std(y))

# Split data
batas = int(len(y) * 0.75)
acak = np.random.RandomState(99).permutation(len(y))
X_train, xtest = np.asarray(xs)[acak[:batas]], np.asarray(xs)[acak[batas:]]
y_latih, y_test = np.asarray(y)[acak[:batas]], np.asarray(y)[acak[batas:]]

# Training model
regresor = Lasso(alpha=0.1)
regresor.fit(X_train, y_latih)
hasil = regresor.predict(xtest)

# Evaluasi model
mse = mean_squared_error(y_test, hasil)
print("MSE:", mse)
print("RMSE:", np.sqrt(mse))
skor_cv = cross_val_score(regresor, xs, y, cv=10, scoring="r2")
print("Rata-rata cross validation:", skor_cv.mean())

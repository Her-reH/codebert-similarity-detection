# Prediksi harga rumah dengan regresi linear
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

rng = np.random.default_rng(5)
n = 200
luas = rng.uniform(36, 250, n)
kamar = rng.integers(1, 6, n)
umur = rng.uniform(0, 30, n)
harga = 150 + 4.2 * luas + 35 * kamar - 3.5 * umur + rng.normal(0, 40, n)

X = np.column_stack([luas, kamar, umur])
X_train, X_test, y_train, y_test = train_test_split(X, harga, test_size=0.2, random_state=5)

reg = LinearRegression()
reg.fit(X_train, y_train)
y_pred = reg.predict(X_test)

print("Koefisien (luas, kamar, umur):", np.round(reg.coef_, 3))
print("Intercept:", round(reg.intercept_, 3))
print("MAE :", round(mean_absolute_error(y_test, y_pred), 2))
print("RMSE:", round(np.sqrt(mean_squared_error(y_test, y_pred)), 2))
print("R2  :", round(r2_score(y_test, y_pred), 4))

rumah_baru = np.array([[120, 3, 5]])
print("Perkiraan harga rumah 120 m2, 3 kamar, umur 5 tahun:", round(reg.predict(rumah_baru)[0], 1), "juta")

import numpy as np
from sklearn.linear_model import LinearRegression

acak = np.random.default_rng(23)
banyak = 120
X = np.column_stack([
    acak.uniform(45, 260, banyak),
    acak.integers(1, 5, banyak),
    acak.uniform(0, 1, banyak) < 0.3,
]).astype(float)
harga = X @ np.array([4.0, 28.0, 70.0]) + 100 + acak.normal(0, 30, banyak)

X_aug = np.hstack([np.ones((banyak, 1)), X])
theta = np.linalg.inv(X_aug.T @ X_aug) @ X_aug.T @ harga
print("Persamaan normal  :", np.round(theta, 3))

sk = LinearRegression().fit(X, harga)
print("scikit-learn      :", np.round(np.r_[sk.intercept_, sk.coef_], 3))
print("Selisih maksimum  :", np.abs(theta - np.r_[sk.intercept_, sk.coef_]).max())

tebak = X_aug @ theta
ss_res = ((harga - tebak) ** 2).sum()
ss_tot = ((harga - harga.mean()) ** 2).sum()
print("R2 manual         :", round(1 - ss_res / ss_tot, 4))

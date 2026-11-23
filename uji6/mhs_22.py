import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

features, tgt = load_diabetes(return_X_y=True)
print("Fitur: {}".format(np.shape(features)[1]))
print("Standar deviasi target:", np.std(tgt))
pembagian = train_test_split(features, tgt, test_size=0.25, random_state=10)
X_train, X_test, y_train, test_y = pembagian

algo = Ridge(alpha=5.0).fit(X_train, y_train)
y_hat = algo.predict(X_test)
mse = mean_squared_error(test_y, y_hat)
print("MSE: {}".format(mse))
print("RMSE: {}".format(np.sqrt(mse)))
nilai = sum([(a - b) ** 2 for a, b in zip(test_y, y_hat)]) / len(test_y)
print("Galat kuadrat rata-rata: {}".format(nilai))

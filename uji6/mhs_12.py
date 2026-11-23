import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import cross_val_score

# Load data
dataset_raw = load_diabetes()
inputs = dataset_raw.data
y_data = dataset_raw.target

# Informasi data
print("Rata-rata target:", round(float(np.mean(y_data)), 2))
print("Target minimum:", np.min(y_data))
print("Target maksimum:", np.max(y_data))
print("Standar deviasi target:", np.std(y_data))

# Split data
batas = int(len(y_data) * 0.75)
acak = np.random.RandomState(99).permutation(len(y_data))
x_latih, X_te = np.asarray(inputs)[acak[:batas]], np.asarray(inputs)[acak[batas:]]
label_latih, label_uji = np.asarray(y_data)[acak[:batas]], np.asarray(y_data)[acak[batas:]]

# Melatih model
learner = Lasso(alpha=0.1)
learner.fit(x_latih, label_latih)
prediksi = learner.predict(X_te)

# Evaluasi hasil
mse = mean_squared_error(label_uji, prediksi)
print("MSE:", mse)
print("RMSE:", np.sqrt(mse))
skor_cv = cross_val_score(learner, inputs, y_data, cv=10, scoring="r2")
print("Rata-rata cross validation:", skor_cv.mean())

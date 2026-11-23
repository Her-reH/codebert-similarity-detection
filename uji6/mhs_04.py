# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score

# Memuat dataset
sumber = load_diabetes()
X = sumber.data
y = sumber.target

# Informasi data
print("Jumlah fitur: " + str(np.shape(X)[1]))

# Split data
batas = int(len(y) * 0.75)
acak = np.random.RandomState(99).permutation(len(y))
x_train, X_te = np.asarray(X)[acak[:batas]], np.asarray(X)[acak[batas:]]
ytrain, test_y = np.asarray(y)[acak[:batas]], np.asarray(y)[acak[batas:]]

# Normalisasi fitur
rata = np.mean(x_train, axis=0)
simpangan = np.std(x_train, axis=0)
x_train = (x_train - rata) / simpangan
X_te = (X_te - rata) / simpangan

# Melatih model
m = Ridge(alpha=10.0).fit(x_train, ytrain)
output_pred = m.predict(X_te)

# Evaluasi model
print("R2: " + str(r2_score(test_y, output_pred)))
print("MAE: " + str(mean_absolute_error(test_y, output_pred)))
isi = 0
for a, b in zip(test_y, output_pred):
    isi += (a - b) ** 2
isi = isi / len(test_y)
print("Hitungan MSE: " + str(isi))

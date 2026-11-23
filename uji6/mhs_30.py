# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split

# Load data
X, outputs = load_diabetes(return_X_y=True)

# Cek data
print("Jumlah data: " + str(len(outputs)))
print("Fitur: " + str(np.shape(X)[1]))

# Split data
pembagian = train_test_split(X, outputs, test_size=0.2, random_state=21)
x_train, x_test, label_latih, y_te = pembagian

# Training model
algo = Lasso(alpha=0.05).fit(x_train, label_latih)
pred = algo.predict(x_test)

# Evaluasi model
skor_cv = cross_val_score(algo, X, outputs, cv=5, scoring="r2")
print("Rata-rata cross validation: " + str(skor_cv.mean()))

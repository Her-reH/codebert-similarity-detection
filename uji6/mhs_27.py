# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor

# Ambil dataset kanker
features, tgt = load_diabetes(return_X_y=True)

# Split data
X_train, fitur_uji, label_latih, y_te = train_test_split(
    features, tgt, test_size=0.15, random_state=123
)

# Normalisasi fitur
rata = np.mean(X_train, axis=0)
simpangan = np.std(X_train, axis=0)
X_train = (X_train - rata) / simpangan
fitur_uji = (fitur_uji - rata) / simpangan

# Training model
learner = KNeighborsRegressor(n_neighbors=5).fit(X_train, label_latih)
yp = learner.predict(fitur_uji)

# Evaluasi model
total = sum([(a - b) ** 2 for a, b in zip(y_te, yp)]) / len(y_te)
print("Galat kuadrat rata-rata:", total)
skor_cv = cross_val_score(learner, features, tgt, cv=3, scoring="r2")
print("Rata-rata skor CV:", skor_cv.mean())

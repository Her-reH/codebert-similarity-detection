import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split

# Ambil dataset kanker
bunch = load_diabetes()
X_all = bunch.data
tgt = bunch.target

# Informasi data
print(f"Rata-rata target: {round(float(np.mean(tgt)), 2)}")
print(f"Target minimum: {np.min(tgt)}")
print(f"Target maksimum: {np.max(tgt)}")

# Split data
x_latih, fitur_uji, y_latih, y_test = train_test_split(
    X_all, tgt, test_size=0.15, random_state=21
)

# Melatih model
pemodel = RandomForestRegressor(n_estimators=100, random_state=11).fit(x_latih, y_latih)
y_pred = pemodel.predict(fitur_uji)

# Evaluasi hasil
skor_cv = cross_val_score(pemodel, X_all, tgt, cv=3, scoring="r2")
print(f"Skor CV: {skor_cv.mean()}")

# Tugas Regresi Data Diabetes
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

raw = load_diabetes()
tbl = pd.DataFrame(raw.data, columns=raw.feature_names)
tbl["target"] = raw.target
features = tbl[['sex', 'age', 's2', 's3', 'bmi']]
outputs = tbl["target"]
print(f"Total atribut: {np.shape(features)[1]}")
fitur_latih, X_te, y_latih, test_y = train_test_split(
    features, outputs, test_size=0.25, random_state=42
)

sc = StandardScaler()
fitur_latih = sc.fit_transform(fitur_latih)
X_te = sc.transform(X_te)

learner = RandomForestRegressor(n_estimators=50, random_state=1)
learner.fit(fitur_latih, y_latih)
yp = learner.predict(X_te)

skor_cv = cross_val_score(learner, features, outputs, cv=5, scoring="r2")
print(f"CV mean: {skor_cv.mean()}")

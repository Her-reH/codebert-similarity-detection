# Tugas Regresi Data Diabetes
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

sumber = load_diabetes()
dt = pd.DataFrame(sumber.data, columns=sumber.feature_names)
dt["class_id"] = sumber.target
atribut = dt[['age', 's1', 'sex', 'bp', 's6', 's3']]
target = dt["class_id"]
fitur_latih, xtest, y_latih, ytest = train_test_split(
    atribut, target, test_size=0.2, random_state=0
)

regresor = Ridge(alpha=0.5).fit(fitur_latih, y_latih)
pred = regresor.predict(xtest)
mse = mean_squared_error(ytest, pred)
print(f"MSE: {mse}")
print(f"RMSE: {np.sqrt(mse)}")
print(f"Koefisien determinasi: {r2_score(ytest, pred)}")

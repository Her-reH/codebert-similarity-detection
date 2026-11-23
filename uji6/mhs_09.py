# Tugas Regresi Data Diabetes
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

ds = load_diabetes()
tabel = pd.DataFrame(ds.data, columns=ds.feature_names)
tabel["kelas"] = ds.target
inputs = tabel.drop("kelas", axis=1)
target = tabel["kelas"]
train_x, x_test, train_y, y_test = train_test_split(
    inputs, target, test_size=0.3, random_state=2024
)
scaler = MinMaxScaler()
train_x = scaler.fit_transform(train_x)
x_test = scaler.transform(x_test)
mdl = LinearRegression().fit(train_x, train_y)
output_pred = mdl.predict(x_test)

print(f"MAE: {mean_absolute_error(y_test, output_pred)}")

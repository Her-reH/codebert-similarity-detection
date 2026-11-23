import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

datanya = load_diabetes(as_frame=True).frame
variabel = datanya.drop(columns="target")
target = datanya["target"]

print(f"Rata-rata target: {round(float(np.mean(target)), 2)}")
print(f"Target minimum: {np.min(target)}")
print(f"Target maksimum: {np.max(target)}")
print("Standar deviasi target:", np.std(target))
x_train, test_x, ytrain, test_y = train_test_split(variabel, target, train_size=0.85, shuffle=True, random_state=99)
mdl = make_pipeline(StandardScaler(), Ridge(alpha=0.5))
mdl.fit(x_train, ytrain)
yp = mdl.predict(test_x)
tmp = 0
for a, b in zip(test_y, yp):
    tmp += (a - b) ** 2
tmp = tmp / len(test_y)
print(f"MSE manual: {tmp}")
for n in range(3):
    print("Aktual:", test_y[n] if not hasattr(test_y, "iloc") else test_y.iloc[n], "Prediksi:", round(float(yp[n]), 1))

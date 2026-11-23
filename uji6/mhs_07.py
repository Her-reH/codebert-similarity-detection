import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

obj = load_diabetes()
xs = obj.data
kelas = obj.target
print("Standar deviasi target:", np.std(kelas))
print("Rata-rata target: {}".format(round(float(np.mean(kelas)), 2)))
print("Target minimum: {}".format(np.min(kelas)))
print("Target maksimum: {}".format(np.max(kelas)))

x_train, X_te, y_train, y_te = train_test_split(
    xs, kelas, test_size=0.15, random_state=0
)

clf = make_pipeline(StandardScaler(), Lasso(alpha=0.01))
clf.fit(x_train, y_train)
yp = clf.predict(X_te)

print("MAE: {}".format(mean_absolute_error(y_te, yp)))

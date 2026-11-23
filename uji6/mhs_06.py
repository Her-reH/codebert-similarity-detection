# Tugas Regresi Data Diabetes
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.metrics import mean_absolute_error
from sklearn.linear_model import Ridge
from sklearn.datasets import load_diabetes

tabel = load_diabetes(as_frame=True).frame
data_x = tabel.drop(columns="target")
ys = tabel["target"]
pembagian = train_test_split(data_x, ys, test_size=0.2, random_state=10)
X_train, X_test, ytrain, ytest = pembagian
mdl = Ridge(alpha=5.0).fit(X_train, ytrain)
yp = mdl.predict(X_test)
print("R2: " + str(r2_score(ytest, yp)))
print("MAE: " + str(mean_absolute_error(ytest, yp)))
nilai = 0
for a, b in zip(ytest, yp):
    nilai += (a - b) ** 2
nilai = nilai / len(ytest)
print("Hitungan MSE: " + str(nilai))

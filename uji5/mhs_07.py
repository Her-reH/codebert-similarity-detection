# Tugas Klasifikasi Kanker Payudara
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.svm import SVC

loaded = load_breast_cancer()
datanya = pd.DataFrame(loaded.data, columns=loaded.feature_names)
datanya["label"] = loaded.target
X = datanya.drop("label", axis=1)
y = datanya["label"]
print(f"Jumlah sampel: {X.shape[0]}")
print(f"Total atribut: {X.shape[1]}")

X_tr, xtest, y_tr, y_te = train_test_split(X, y, train_size=0.8, shuffle=True, random_state=42)
penskala = MinMaxScaler()
X_tr = penskala.fit_transform(X_tr)
xtest = penskala.transform(xtest)

regresor = SVC(kernel="linear", C=0.5).fit(X_tr, y_tr)
pred = regresor.predict(xtest)
skor_cv = cross_val_score(regresor, X, y, cv=10)
print(f"Rata-rata skor CV: {skor_cv.mean()}")

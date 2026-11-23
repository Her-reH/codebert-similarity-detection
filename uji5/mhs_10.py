# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

dt = load_breast_cancer(as_frame=True).frame
features = dt.drop(columns="target")
ys = dt["target"]
print("Jumlah data: {}".format(features.shape[0]))
print("Banyak fitur: {}".format(features.shape[1]))
print("Nilai rata-rata fitur pertama:", round(float(np.mean(np.asarray(features)[:, 0])), 3))
x_train, xtest, train_y, ytest = train_test_split(
    features, ys, test_size=0.3, random_state=42
)
skala = StandardScaler()
x_train = skala.fit_transform(x_train)
xtest = skala.transform(xtest)

estimator = RandomForestClassifier(n_estimators=100, random_state=3).fit(x_train, train_y)
yp = estimator.predict(xtest)

jumlah = 0
for a, b in zip(ytest, yp):
    if a == b:
        jumlah += 1
print("Akurasi manual: {}".format(jumlah / len(ytest)))
skor_cv = cross_val_score(estimator, features, ys, cv=5)
print("Skor CV: {}".format(skor_cv.mean()))

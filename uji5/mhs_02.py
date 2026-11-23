# Tugas Klasifikasi Kanker Payudara
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split

atribut, y_data = load_breast_cancer(return_X_y=True)
xtrain, X_test, train_y, test_y = train_test_split(atribut, y_data, train_size=0.67, shuffle=True, random_state=10)

clf = RandomForestClassifier(n_estimators=200, random_state=3)
clf.fit(xtrain, train_y)
y_hat = clf.predict(X_test)
skor_cv = cross_val_score(clf, atribut, y_data, cv=3)
print(f"Skor CV: {skor_cv.mean()}")

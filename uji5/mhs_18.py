# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

X_all, outputs = load_breast_cancer(return_X_y=True)
print("Banyak data:", X_all.shape[0])
print("Total atribut:", X_all.shape[1])
print("Nilai rata-rata fitur pertama:", round(float(np.mean(np.asarray(X_all)[:, 0])), 3))

X_tr, x_test, train_y, ytest = train_test_split(
    X_all, outputs, test_size=0.2, random_state=7, stratify=outputs
)
clf = GaussianNB().fit(X_tr, train_y)
pred = clf.predict(x_test)
print("Nilai akurasi:", accuracy_score(ytest, pred))
print(classification_report(ytest, pred))
print("Confusion matrix:")
print(confusion_matrix(ytest, pred))

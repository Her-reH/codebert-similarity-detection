# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import classification_report
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

# Load data
data_asli = load_breast_cancer()
X = data_asli.data
ys = data_asli.target

# Informasi data
print("Sebaran label: {}".format(np.bincount(ys)))
print("Nilai rata-rata fitur pertama:", round(float(np.mean(np.asarray(X)[:, 0])), 3))

# Split data
x_latih, x_uji, y_train, y_uji = train_test_split(X, ys, train_size=0.7, shuffle=True, random_state=21)

# Training model
mdl = SVC(kernel="rbf", C=2.0).fit(x_latih, y_train)
y_hat = mdl.predict(x_uji)

# Evaluasi model
print(classification_report(y_uji, y_hat))
skor_cv = cross_val_score(mdl, X, ys, cv=3)
print("CV mean: {}".format(skor_cv.mean()))
print("Precision: {}".format(precision_score(y_uji, y_hat)))
print("Recall: {}".format(recall_score(y_uji, y_hat)))
print("F1: {}".format(f1_score(y_uji, y_hat)))

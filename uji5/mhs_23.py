# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

# Ambil dataset kanker
x_data, data_y = load_breast_cancer(return_X_y=True)

# Split data
X_train, X_test, ytrain, y_uji = train_test_split(x_data, data_y, train_size=0.67, shuffle=True, random_state=99)

# Normalisasi fitur
rata = np.mean(X_train, axis=0)
simpangan = np.std(X_train, axis=0)
X_train = (X_train - rata) / simpangan
X_test = (X_test - rata) / simpangan

# Training model
clf = GaussianNB().fit(X_train, ytrain)
tebakan = clf.predict(X_test)

# Evaluasi model
print("Precision: " + str(precision_score(y_uji, tebakan)))
print("Recall: " + str(recall_score(y_uji, tebakan)))
print("F1: " + str(f1_score(y_uji, tebakan)))

# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

# Memuat dataset
X, tgt = load_breast_cancer(return_X_y=True)

# Membagi data latih dan data uji
x_train, X_te, y_latih, y_te = train_test_split(X, tgt, train_size=0.67, shuffle=True, random_state=99)

# Normalisasi fitur
rata = np.mean(x_train, axis=0)
simpangan = np.std(x_train, axis=0)
x_train = (x_train - rata) / simpangan
X_te = (X_te - rata) / simpangan

# Melatih model
m = GaussianNB().fit(x_train, y_latih)
output_pred = m.predict(X_te)

# Evaluasi hasil
print("Precision: " + str(precision_score(y_te, output_pred)))
print("Recall: " + str(recall_score(y_te, output_pred)))
print("F1: " + str(f1_score(y_te, output_pred)))

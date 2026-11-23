# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split

# Memuat dataset
fitur, y_data = load_breast_cancer(return_X_y=True)

# Split data
train_x, test_x, y_tr, test_y = train_test_split(fitur, y_data, train_size=0.67, shuffle=True, random_state=99)

# Normalisasi fitur
rata = np.mean(train_x, axis=0)
simpangan = np.std(train_x, axis=0)
train_x = (train_x - rata) / simpangan
test_x = (test_x - rata) / simpangan

# Training model
mdl = RandomForestClassifier(n_estimators=50, random_state=0).fit(train_x, y_tr)
hasil = mdl.predict(test_x)

# Evaluasi model
print(f"Accuracy: {accuracy_score(test_y, hasil)}")
print(f"Precision: {precision_score(test_y, hasil)}")
print(f"Recall: {recall_score(test_y, hasil)}")
print(f"F1: {f1_score(test_y, hasil)}")

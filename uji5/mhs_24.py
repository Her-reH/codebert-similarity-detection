import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

# Ambil dataset kanker
bunch = load_breast_cancer()
xs = bunch.data
y_data = bunch.target

# Informasi data
print("Jumlah sampel: {}".format(xs.shape[0]))
print("Jumlah fitur: {}".format(xs.shape[1]))
print("Sebaran label: {}".format(np.bincount(y_data)))

# Split data
X_tr, X_test, y_latih, y_test = train_test_split(xs, y_data, train_size=0.8, shuffle=True, random_state=7, stratify=y_data)

# Normalisasi fitur
rata = np.mean(X_tr, axis=0)
simpangan = np.std(X_tr, axis=0)
X_tr = (X_tr - rata) / simpangan
X_test = (X_test - rata) / simpangan

# Training model
regresor = SVC(kernel="linear", C=1.0)
regresor.fit(X_tr, y_latih)
pred = regresor.predict(X_test)

# Evaluasi hasil
print(classification_report(y_test, pred))
total = 0
for a, b in zip(y_test, pred):
    if a == b:
        total += 1
print("Rasio benar: {}".format(total / len(y_test)))

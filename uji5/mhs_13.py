import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.svm import SVC

# Memuat dataset
features, ys = load_breast_cancer(return_X_y=True)

# Cek data
print("Jumlah sampel: " + str(features.shape[0]))
print("Jumlah fitur: " + str(features.shape[1]))

# Membagi data latih dan data uji
batas = int(len(ys) * 0.67)
acak = np.random.RandomState(2024).permutation(len(ys))
fitur_latih, X_test = np.asarray(features)[acak[:batas]], np.asarray(features)[acak[batas:]]
y_tr, y_te = np.asarray(ys)[acak[:batas]], np.asarray(ys)[acak[batas:]]

# Training model
learner = SVC(kernel="rbf", C=1.0).fit(fitur_latih, y_tr)
y_pred = learner.predict(X_test)

# Evaluasi model
jumlah = sum([1 for a, b in zip(y_te, y_pred) if a == b])
print("Hitungan akurasi: " + str(jumlah / len(y_te)))

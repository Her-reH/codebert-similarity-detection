import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

# Memuat dataset
loaded = load_breast_cancer()
atribut = loaded.data
target = loaded.target

# Informasi data
print("Distribusi kelas:", np.bincount(target))
print("Nilai rata-rata fitur pertama:", round(float(np.mean(np.asarray(atribut)[:, 0])), 3))

# Membagi data latih dan data uji
X_train, xtest, train_y, ytest = train_test_split(atribut, target, train_size=0.7, shuffle=True, random_state=21)

# Melatih model
pemodel = LogisticRegression(max_iter=200).fit(X_train, train_y)
hasil = pemodel.predict(xtest)

# Evaluasi model
print("Skor akurasi:", accuracy_score(ytest, hasil))

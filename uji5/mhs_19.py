import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

dataset_raw = load_breast_cancer()
dt = pd.DataFrame(dataset_raw.data, columns=dataset_raw.feature_names)
dt["class_id"] = dataset_raw.target
atribut = dt.drop("class_id", axis=1)
kelas = dt["class_id"]

print("Jumlah per kelas: {}".format(np.bincount(kelas)))
unik, banyak = np.unique(kelas, return_counts=True)
for u, b in zip(unik, banyak):
    print("Jumlah per kelas: {}".format((u, b)))
X_tr, xtest, label_latih, y_uji = train_test_split(atribut, kelas, train_size=0.67, shuffle=True, random_state=42)

std = StandardScaler()
X_tr = std.fit_transform(X_tr)
xtest = std.transform(xtest)

m = SVC(kernel="rbf", C=1.0).fit(X_tr, label_latih)
tebakan = m.predict(xtest)
print("Accuracy: {}".format(accuracy_score(y_uji, tebakan)))
print("Confusion matrix:")
print(confusion_matrix(y_uji, tebakan))

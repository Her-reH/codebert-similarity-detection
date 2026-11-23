import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

sumber = load_breast_cancer()
datanya = pd.DataFrame(sumber.data, columns=sumber.feature_names)
datanya["class_id"] = sumber.target
features = datanya.drop("class_id", axis=1)
outputs = datanya["class_id"]
print("Jumlah per kelas: {}".format(np.bincount(outputs)))
unik, banyak = np.unique(outputs, return_counts=True)
for u, b in zip(unik, banyak):
    print("Jumlah per kelas: {}".format((u, b)))

xtrain, fitur_uji, ytrain, y_test = train_test_split(features, outputs, train_size=0.67, shuffle=True, random_state=42)
scaler = StandardScaler()
xtrain = scaler.fit_transform(xtrain)
fitur_uji = scaler.transform(fitur_uji)
clf = SVC(kernel="rbf", C=1.0).fit(xtrain, ytrain)
prediksi = clf.predict(fitur_uji)

print("Accuracy: {}".format(accuracy_score(y_test, prediksi)))
print("Confusion matrix:")
print(confusion_matrix(y_test, prediksi))

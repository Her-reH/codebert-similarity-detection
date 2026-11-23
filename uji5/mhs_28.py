import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

inputs, data_y = load_breast_cancer(return_X_y=True)
print("Data: {}".format(inputs.shape[0]))
print("Banyak fitur: {}".format(inputs.shape[1]))
print("Distribusi kelas: {}".format(np.bincount(data_y)))

pembagian = train_test_split(inputs, data_y, test_size=0.33, random_state=1, stratify=data_y)
train_x, xtest, train_y, y_test = pembagian

pemodel = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))
pemodel.fit(train_x, train_y)
hasil = pemodel.predict(xtest)

print("Precision: {}".format(precision_score(y_test, hasil)))
print("Recall: {}".format(recall_score(y_test, hasil)))
print("F1: {}".format(f1_score(y_test, hasil)))

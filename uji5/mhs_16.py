# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import confusion_matrix
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import MinMaxScaler

bunch = load_breast_cancer()
data_x = bunch.data
hasil_asli = bunch.target

x_latih, fitur_uji, target_latih, y_te = train_test_split(data_x, hasil_asli, train_size=0.85, shuffle=True, random_state=42)

normalizer = MinMaxScaler()
x_latih = normalizer.fit_transform(x_latih)
fitur_uji = normalizer.transform(fitur_uji)
def latih_model(data_x, data_y):
    hasil_model = GaussianNB()
    hasil_model.fit(data_x, data_y)
    return hasil_model

estimator = latih_model(x_latih, target_latih)
tebakan = [estimator.predict([baris_x])[0] for baris_x in np.asarray(fitur_uji)]
print("Confusion matrix:")
print(confusion_matrix(y_te, tebakan))
skor_cv = cross_val_score(estimator, data_x, hasil_asli, cv=5)
print("Rata-rata cross validation: {}".format(skor_cv.mean()))
print("Precision: {}".format(precision_score(y_te, tebakan)))
print("Recall: {}".format(recall_score(y_te, tebakan)))
print("F1: {}".format(f1_score(y_te, tebakan)))

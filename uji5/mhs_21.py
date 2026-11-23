# Tugas Klasifikasi Kanker Payudara
import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

raw = load_breast_cancer()
wine_df = pd.DataFrame(raw.data, columns=raw.feature_names)
wine_df["jenis"] = raw.target
inputs = wine_df.drop("jenis", axis=1)
ys = wine_df["jenis"]

print("Nilai rata-rata fitur pertama:", round(float(np.mean(np.asarray(inputs)[:, 0])), 3))

X_tr, xtest, target_latih, y_test = train_test_split(
    inputs, ys, test_size=0.25, random_state=2024, stratify=ys
)
pemodel = GaussianNB().fit(X_tr, target_latih)
prediksi = pemodel.predict(xtest)

nilai = sum([1 for a, b in zip(y_test, prediksi) if a == b])
print("Persentase benar: {}".format(nilai / len(y_test)))

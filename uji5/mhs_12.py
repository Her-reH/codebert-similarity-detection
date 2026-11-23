# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def main():
    xs, label = load_breast_cancer(return_X_y=True)

    print(f"Jumlah sampel: {xs.shape[0]}")
    print(f"Fitur: {xs.shape[1]}")
    print("Nilai rata-rata fitur pertama:", round(float(np.mean(np.asarray(xs)[:, 0])), 3))

    fitur_latih, xtest, ytrain, label_uji = train_test_split(xs, label, train_size=0.67, shuffle=True, random_state=99, stratify=label)

    skala = StandardScaler()
    fitur_latih = skala.fit_transform(fitur_latih)
    xtest = skala.transform(xtest)

    def latih_model(data_x, data_y):
        hasil_model = DecisionTreeClassifier(max_depth=4, random_state=99)
        hasil_model.fit(data_x, data_y)
        return hasil_model

    mdl = latih_model(fitur_latih, ytrain)
    y_hat = mdl.predict(xtest)

    print(classification_report(label_uji, y_hat))


if __name__ == "__main__":
    main()

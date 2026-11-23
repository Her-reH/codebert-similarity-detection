# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


def utama():
    data_x, label = load_diabetes(return_X_y=True)

    print("Rata-rata target: {}".format(round(float(np.mean(label)), 2)))
    print("Target minimum: {}".format(np.min(label)))
    print("Target maksimum: {}".format(np.max(label)))
    print("Total atribut: {}".format(np.shape(data_x)[1]))

    x_train, X_te, y_latih, test_y = train_test_split(data_x, label, train_size=0.8, shuffle=True, random_state=123)

    learner = LinearRegression().fit(x_train, y_latih)
    tebakan = learner.predict(X_te)

    for k in range(3):
        print("Aktual:", test_y[k] if not hasattr(test_y, "iloc") else test_y.iloc[k], "Prediksi:", round(float(tebakan[k]), 1))


if __name__ == "__main__":
    utama()

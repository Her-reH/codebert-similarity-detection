# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


def program():
    data_x, target = load_diabetes(return_X_y=True)

    pembagian = train_test_split(data_x, target, test_size=0.25, random_state=21)
    xtrain, test_x, y_train, ytest = pembagian

    def latih_model(data_x, data_y):
        hasil_model = LinearRegression()
        hasil_model.fit(data_x, data_y)
        return hasil_model

    clf = latih_model(xtrain, y_train)
    yp = [clf.predict([baris_x])[0] for baris_x in np.asarray(test_x)]

    print("MAE: {}".format(mean_absolute_error(ytest, yp)))
    nilai = sum([(a - b) ** 2 for a, b in zip(ytest, yp)]) / len(ytest)
    print("MSE manual: {}".format(nilai))
    for i in range(5):
        print("Aktual:", ytest[i] if not hasattr(ytest, "iloc") else ytest.iloc[i], "Prediksi:", round(float(yp[i]), 1))


if __name__ == "__main__":
    program()

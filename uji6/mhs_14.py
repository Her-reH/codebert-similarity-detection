# Tugas Regresi Data Diabetes
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor


def program():
    sumber = load_diabetes()
    inputs = sumber.data
    label = sumber.target

    X_train, x_uji, ytrain, y_uji = train_test_split(inputs, label, train_size=0.85, shuffle=True, random_state=2024)

    rata = np.mean(X_train, axis=0)
    simpangan = np.std(X_train, axis=0)
    X_train = (X_train - rata) / simpangan
    x_uji = (x_uji - rata) / simpangan

    def latih_model(data_x, data_y):
        hasil_model = DecisionTreeRegressor(max_depth=6, random_state=42)
        hasil_model.fit(data_x, data_y)
        return hasil_model

    pemodel = latih_model(X_train, ytrain)
    tebakan = [pemodel.predict([baris_x])[0] for baris_x in np.asarray(x_uji)]

    mse = mean_squared_error(y_uji, tebakan)
    print(f"MSE: {mse}")
    print(f"RMSE: {np.sqrt(mse)}")
    print(f"MAE: {mean_absolute_error(y_uji, tebakan)}")
    skor_cv = cross_val_score(pemodel, inputs, label, cv=5, scoring="r2")
    print(f"Rata-rata skor CV: {skor_cv.mean()}")


if __name__ == "__main__":
    program()

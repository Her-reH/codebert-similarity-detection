# Tugas Regresi Data Diabetes
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor


def proses():
    loaded = load_diabetes()
    dataset = pd.DataFrame(loaded.data, columns=loaded.feature_names)
    dataset["jenis"] = loaded.target
    X = dataset.drop("jenis", axis=1)
    y_data = dataset["jenis"]

    print("Jumlah fitur: " + str(np.shape(X)[1]))
    print("Standar deviasi target:", np.std(y_data))

    X_train, X_te, y_tr, y_test = train_test_split(X, y_data, train_size=0.75, shuffle=True, random_state=2024)

    algo = DecisionTreeRegressor(max_depth=6, random_state=0).fit(X_train, y_tr)
    hasil = algo.predict(X_te)

    print("Koefisien determinasi: " + str(r2_score(y_test, hasil)))
    print("MAE: " + str(mean_absolute_error(y_test, hasil)))
    for idx in range(5):
        print("Aktual:", y_test[idx] if not hasattr(y_test, "iloc") else y_test.iloc[idx], "Prediksi:", round(float(hasil[idx]), 1))


if __name__ == "__main__":
    proses()

import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split


def run():
    data_df = load_diabetes(as_frame=True).frame
    inputs = data_df.drop(columns="target")
    data_y = data_df["target"]

    print(f"Banyak data: {len(data_y)}")
    print(f"Jumlah fitur: {np.shape(inputs)[1]}")

    fitur_latih, fitur_uji, label_latih, label_uji = train_test_split(inputs, data_y, train_size=0.85, shuffle=True, random_state=10)

    estimator = RandomForestRegressor(n_estimators=200, random_state=11)
    estimator.fit(fitur_latih, label_latih)
    pred = estimator.predict(fitur_uji)

    mse = mean_squared_error(label_uji, pred)
    print(f"MSE: {mse}")
    print(f"RMSE: {np.sqrt(mse)}")
    print(f"R-squared: {r2_score(label_uji, pred)}")
    skor_cv = cross_val_score(estimator, inputs, data_y, cv=10, scoring="r2")
    print(f"CV mean: {skor_cv.mean()}")


if __name__ == "__main__":
    run()

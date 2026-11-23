import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split


def program():
    raw_df = load_diabetes(as_frame=True).frame
    X_all = raw_df.drop(columns="target")
    y = raw_df["target"]

    print("Banyak data: " + str(len(y)))
    print("Fitur: " + str(np.shape(X_all)[1]))

    x_train, x_test, y_tr, ytest = train_test_split(X_all, y, train_size=0.85, shuffle=True, random_state=10)

    regresor = Lasso(alpha=0.05)
    regresor.fit(x_train, y_tr)
    y_pred = regresor.predict(x_test)

    mse = mean_squared_error(ytest, y_pred)
    print("MSE: " + str(mse))
    print("RMSE: " + str(np.sqrt(mse)))


if __name__ == "__main__":
    program()

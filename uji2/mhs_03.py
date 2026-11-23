import numpy as np
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error


def buat_data(jumlah=180, seed=8):
    acak = np.random.RandomState(seed)
    luas = acak.normal(110, 40, jumlah).clip(30, None)
    lantai = acak.randint(1, 4, jumlah)
    dekat_sekolah = acak.binomial(1, 0.5, jumlah)
    harga = 90 + 5 * luas + 40 * lantai + 25 * dekat_sekolah + acak.normal(0, 45, jumlah)
    return np.c_[luas, lantai, dekat_sekolah], harga


def rmse(asli, tebakan):
    return mean_squared_error(asli, tebakan) ** 0.5


def bandingkan(model_model, x_latih, x_uji, y_latih, y_uji):
    hasil = {}
    for nama, model in model_model.items():
        model.fit(x_latih, y_latih)
        hasil[nama] = rmse(y_uji, model.predict(x_uji))
    return hasil


if __name__ == "__main__":
    x, y = buat_data()
    x_latih, x_uji, y_latih, y_uji = train_test_split(x, y, random_state=8)
    daftar = {"Linear": LinearRegression(), "Ridge a=1": Ridge(alpha=1.0), "Ridge a=10": Ridge(alpha=10.0)}
    for nama, nilai in bandingkan(daftar, x_latih, x_uji, y_latih, y_uji).items():
        print(f"{nama:12s} RMSE = {nilai:.2f}")

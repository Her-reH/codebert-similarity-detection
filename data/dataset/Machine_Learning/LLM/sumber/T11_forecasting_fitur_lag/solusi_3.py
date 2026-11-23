import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


class EksperimenKampus:
    def jalankan(self):
        SEED = 109
        N_DAYS = 620
        rng = np.random.default_rng(SEED)
        calendar = pd.date_range("2024-01-01", periods=N_DAYS, freq="D")
        trend = np.linspace(42, 96, N_DAYS)
        weekly = 8.5 * np.sin(np.arange(N_DAYS) * 2 * np.pi / 7)
        annual = 5.2 * np.sin(np.arange(N_DAYS) * 2 * np.pi / 31)
        noise = rng.normal(0, 5.8, N_DAYS)
        sales = np.maximum(4, trend + weekly + annual + noise)
        frame = pd.DataFrame({"tanggal": calendar, "penjualan": sales})
        frame["lag_1"] = frame["penjualan"].shift(1)
        frame["lag_2"] = frame["penjualan"].shift(2)
        frame["lag_7"] = frame["penjualan"].shift(7)
        frame["rerata_7"] = frame["penjualan"].shift(1).rolling(7).mean()
        frame["target_esok"] = frame["penjualan"].shift(-1)
        frame = frame.dropna().reset_index(drop=True)
        fitur = ["lag_1", "lag_2", "lag_7", "rerata_7"]
        X = frame[fitur]
        y = frame["target_esok"]
        batas = int(len(frame) * 0.76)
        X_train, X_test = X.iloc[:batas], X.iloc[batas:]
        y_train, y_test = y.iloc[:batas], y.iloc[batas:]
        model = LinearRegression()
        model.fit(X_train, y_train)
        prediksi = model.predict(X_test)
        mae = mean_absolute_error(y_test, prediksi)
        rmse = np.sqrt(mean_squared_error(y_test, prediksi))
        r2 = r2_score(y_test, prediksi)
        naif = X_test["lag_1"].to_numpy()
        mae_naif = mean_absolute_error(y_test, naif)
        print("=== PERAMALAN PENJUALAN HARIAN ===")
        print("Rentang data:", frame["tanggal"].min().date(), "s/d", frame["tanggal"].max().date())
        print("Jumlah baris siap model:", len(frame))
        print("Ukuran latih/uji:", len(X_train), len(X_test))
        print("Fitur lag:", fitur)
        print("MAE model:", round(mae, 3))
        print("RMSE model:", round(rmse, 3))
        print("R2 periode uji:", round(r2, 4))
        print("MAE baseline lag-1:", round(mae_naif, 3))
        print("Koefisien:", dict(zip(fitur, np.round(model.coef_, 3))))
        print("Intersep:", round(float(model.intercept_), 3))
        print("Contoh aktual/prediksi:")
        print(pd.DataFrame({"aktual": y_test.head(8).to_numpy(), "ramalan": prediksi[:8]}).round(2).to_string(index=False))
        latest = np.array([[sales[-1], sales[-2], sales[-7], sales[-7:].mean()]])
        ramalan_esok = model.predict(latest)[0]
        print("Estimasi penjualan hari berikutnya:", round(float(ramalan_esok), 2))
        print("Selisih baseline dan model:", round(float(mae_naif - mae), 3))
        assert len(X_train) > 30 and len(X_test) > 5
        assert np.isfinite(prediksi).all() and np.isfinite(ramalan_esok)
        print("Pemeriksaan forecasting selesai.")

if __name__ == "__main__":
    EksperimenKampus().jalankan()
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.

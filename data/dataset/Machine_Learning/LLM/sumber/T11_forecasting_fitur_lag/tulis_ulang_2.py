import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def susun_11():
    susun_02 = 73
    susun_01 = 510
    susun_22 = np.random.default_rng(susun_02)
    susun_08 = pd.date_range("2024-01-01", periods=susun_01, freq="D")
    susun_24 = np.linspace(42, 96, susun_01)
    susun_25 = 8.5 * np.sin(np.arange(susun_01) * 2 * np.pi / 7)
    susun_06 = 5.2 * np.sin(np.arange(susun_01) * 2 * np.pi / 31)
    susun_17 = susun_22.normal(0, 8.0, susun_01)
    susun_23 = np.maximum(4, susun_24 + susun_25 + susun_06 + susun_17)
    susun_10 = pd.DataFrame({"tanggal": susun_08, "penjualan": susun_23})
    susun_10["lag_1"] = susun_10["penjualan"].shift(1)
    susun_10["lag_2"] = susun_10["penjualan"].shift(2)
    susun_10["lag_7"] = susun_10["penjualan"].shift(7)
    susun_10["rerata_7"] = susun_10["penjualan"].shift(1).rolling(7).mean()
    susun_10["target_esok"] = susun_10["penjualan"].shift(-1)
    susun_10 = susun_10.dropna().reset_index(drop=True)
    susun_09 = ["lag_1", "lag_2", "lag_7", "rerata_7"]
    susun_03 = susun_10[susun_09]
    susun_26 = susun_10["target_esok"]
    susun_07 = int(len(susun_10) * 0.8)
    susun_05, susun_04 = susun_03.iloc[:susun_07], susun_03.iloc[susun_07:]
    susun_28, susun_27 = susun_26.iloc[:susun_07], susun_26.iloc[susun_07:]
    susun_15 = LinearRegression()
    susun_15.fit(susun_05, susun_28)
    susun_18 = susun_15.predict(susun_04)
    susun_13 = mean_absolute_error(susun_27, susun_18)
    susun_21 = np.sqrt(mean_squared_error(susun_27, susun_18))
    susun_19 = r2_score(susun_27, susun_18)
    susun_16 = susun_04["lag_1"].to_numpy()
    susun_14 = mean_absolute_error(susun_27, susun_16)
    print("=== RINGKASAN RAMALAN PENJUALAN ===")
    print("Rentang data:", susun_10["tanggal"].min().date(), "s/d", susun_10["tanggal"].max().date())
    print("Jumlah baris siap model:", len(susun_10))
    print("Ukuran latih/uji:", len(susun_05), len(susun_04))
    print("Fitur lag:", susun_09)
    print("MAE model:", round(susun_13, 3))
    print("RMSE model:", round(susun_21, 3))
    print("R2 periode uji:", round(susun_19, 4))
    print("MAE baseline lag-1:", round(susun_14, 3))
    print("Koefisien:", dict(zip(susun_09, np.round(susun_15.coef_, 3))))
    print("Intersep:", round(float(susun_15.intercept_), 3))
    print("Contoh aktual/prediksi:")
    print(pd.DataFrame({"aktual": susun_27.head(8).to_numpy(), "ramalan": susun_18[:8]}).round(2).to_string(index=False))
    susun_12 = np.array([[susun_23[-1], susun_23[-2], susun_23[-7], susun_23[-7:].mean()]])
    susun_20 = susun_15.predict(susun_12)[0]
    print("Estimasi penjualan hari berikutnya:", round(float(susun_20), 2))
    print("Selisih baseline dan model:", round(float(susun_14 - susun_13), 3))
    assert len(susun_05) > 30 and len(susun_04) > 5
    assert np.isfinite(susun_18).all() and np.isfinite(susun_20)
    print("Pemeriksaan forecasting selesai.")

if __name__ == "__main__":
    susun_11()
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.
# Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.

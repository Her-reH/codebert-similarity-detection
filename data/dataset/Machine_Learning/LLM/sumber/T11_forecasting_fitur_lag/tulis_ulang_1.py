import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

olah_02 = 41
olah_01 = 430
olah_21 = np.random.default_rng(olah_02)
olah_08 = pd.date_range("2024-01-01", periods=olah_01, freq="D")
olah_23 = np.linspace(42, 96, olah_01)
olah_24 = 8.5 * np.sin(np.arange(olah_01) * 2 * np.pi / 7)
olah_06 = 5.2 * np.sin(np.arange(olah_01) * 2 * np.pi / 31)
olah_16 = olah_21.normal(0, 6.5, olah_01)
olah_22 = np.maximum(4, olah_23 + olah_24 + olah_06 + olah_16)
olah_10 = pd.DataFrame({"tanggal": olah_08, "penjualan": olah_22})
olah_10["lag_1"] = olah_10["penjualan"].shift(1)
olah_10["lag_2"] = olah_10["penjualan"].shift(2)
olah_10["lag_7"] = olah_10["penjualan"].shift(7)
olah_10["rerata_7"] = olah_10["penjualan"].shift(1).rolling(7).mean()
olah_10["target_esok"] = olah_10["penjualan"].shift(-1)
olah_10 = olah_10.dropna().reset_index(drop=True)
olah_09 = ["lag_1", "lag_2", "lag_7", "rerata_7"]
olah_03 = olah_10[olah_09]
olah_25 = olah_10["target_esok"]
olah_07 = int(len(olah_10) * 0.78)
olah_05, olah_04 = olah_03.iloc[:olah_07], olah_03.iloc[olah_07:]
olah_27, olah_26 = olah_25.iloc[:olah_07], olah_25.iloc[olah_07:]
olah_14 = LinearRegression()
olah_14.fit(olah_05, olah_27)
olah_17 = olah_14.predict(olah_04)
olah_12 = mean_absolute_error(olah_26, olah_17)
olah_20 = np.sqrt(mean_squared_error(olah_26, olah_17))
olah_18 = r2_score(olah_26, olah_17)
olah_15 = olah_04["lag_1"].to_numpy()
olah_13 = mean_absolute_error(olah_26, olah_15)
print("=== RINGKASAN RAMALAN PENJUALAN ===")
print("Rentang data:", olah_10["tanggal"].min().date(), "s/d", olah_10["tanggal"].max().date())
print("Jumlah baris siap model:", len(olah_10))
print("Ukuran latih/uji:", len(olah_05), len(olah_04))
print("Fitur lag:", olah_09)
print("MAE model:", round(olah_12, 3))
print("RMSE model:", round(olah_20, 3))
print("R2 periode uji:", round(olah_18, 4))
print("MAE baseline lag-1:", round(olah_13, 3))
print("Koefisien:", dict(zip(olah_09, np.round(olah_14.coef_, 3))))
print("Intersep:", round(float(olah_14.intercept_), 3))
print("Contoh aktual/prediksi:")
print(pd.DataFrame({"aktual": olah_26.head(8).to_numpy(), "ramalan": olah_17[:8]}).round(2).to_string(index=False))
olah_11 = np.array([[olah_22[-1], olah_22[-2], olah_22[-7], olah_22[-7:].mean()]])
olah_19 = olah_14.predict(olah_11)[0]
print("Estimasi penjualan hari berikutnya:", round(float(olah_19), 2))
print("Selisih baseline dan model:", round(float(olah_13 - olah_12), 3))
assert len(olah_05) > 30 and len(olah_04) > 5
assert np.isfinite(olah_17).all() and np.isfinite(olah_19)
print("Pemeriksaan forecasting selesai.")
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.
# Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.
# Baseline lag terakhir memberi pembanding sederhana bagi model regresi.
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.
# Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.
# Baseline lag terakhir memberi pembanding sederhana bagi model regresi.
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.

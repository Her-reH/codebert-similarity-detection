import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

tabel_akhir = 41
tabel_inti = 430
berkas_inti = np.random.default_rng(tabel_akhir)
kelas_mhs = pd.date_range("2024-01-01", periods=tabel_inti, freq="D")
latih_baru = np.linspace(42, 96, tabel_inti)
info_utama = 8.5 * np.sin(np.arange(tabel_inti) * 2 * np.pi / 7)
info_akhir = 5.2 * np.sin(np.arange(tabel_inti) * 2 * np.pi / 31)
berkas_final = berkas_inti.normal(0, 6.5, tabel_inti)
kumpulan_temp = np.maximum(4, latih_baru + info_utama + info_akhir + berkas_final)
rekap_proses = pd.DataFrame({"tanggal": kelas_mhs, "penjualan": kumpulan_temp})
rekap_proses["lag_1"] = rekap_proses["penjualan"].shift(1)
rekap_proses["lag_2"] = rekap_proses["penjualan"].shift(2)
rekap_proses["lag_7"] = rekap_proses["penjualan"].shift(7)
rekap_proses["rerata_7"] = rekap_proses["penjualan"].shift(1).rolling(7).mean()
rekap_proses["target_esok"] = rekap_proses["penjualan"].shift(-1)
rekap_proses = rekap_proses.dropna().reset_index(drop=True)
prediksi_final = ["lag_1", "lag_2", "lag_7", "rerata_7"]
nilai_utama = rekap_proses[prediksi_final]
prediksi_mhs = rekap_proses["target_esok"]
bobot_set = int(len(rekap_proses) * 0.78)
jumlah_akhir, latih_inti = nilai_utama.iloc[:bobot_set], nilai_utama.iloc[bobot_set:]
daftar_akhir, kelas_baru = prediksi_mhs.iloc[:bobot_set], prediksi_mhs.iloc[bobot_set:]
uji_mhs = LinearRegression()
uji_mhs.fit(jumlah_akhir, daftar_akhir)
tabel_proses = uji_mhs.predict(latih_inti)
data_temp = mean_absolute_error(kelas_baru, tabel_proses)
jumlah_mhs = np.sqrt(mean_squared_error(kelas_baru, tabel_proses))
nilai_proses = r2_score(kelas_baru, tabel_proses)
info_inti = latih_inti["lag_1"].to_numpy()
fitur_proses = mean_absolute_error(kelas_baru, info_inti)
print("=== PERAMALAN PENJUALAN HARIAN ===")
print("Rentang data:", rekap_proses["tanggal"].min().date(), "s/d", rekap_proses["tanggal"].max().date())
print("Jumlah baris siap model:", len(rekap_proses))
print("Ukuran latih/uji:", len(jumlah_akhir), len(latih_inti))
print("Fitur lag:", prediksi_final)
print("MAE model:", round(data_temp, 3))
print("RMSE model:", round(jumlah_mhs, 3))
print("R2 periode uji:", round(nilai_proses, 4))
print("MAE baseline lag-1:", round(fitur_proses, 3))
print("Koefisien:", dict(zip(prediksi_final, np.round(uji_mhs.coef_, 3))))
print("Intersep:", round(float(uji_mhs.intercept_), 3))
print("Contoh aktual/prediksi:")
print(pd.DataFrame({"aktual": kelas_baru.head(8).to_numpy(), "ramalan": tabel_proses[:8]}).round(2).to_string(index=False))
daftar_inti = np.array([[kumpulan_temp[-1], kumpulan_temp[-2], kumpulan_temp[-7], kumpulan_temp[-7:].mean()]])
kelas_temp = uji_mhs.predict(daftar_inti)[0]
print("Estimasi penjualan hari berikutnya:", round(float(kelas_temp), 2))
print("Selisih baseline dan model:", round(float(fitur_proses - data_temp), 3))
assert len(jumlah_akhir) > 30 and len(latih_inti) > 5
assert np.isfinite(tabel_proses).all() and np.isfinite(kelas_temp)
print("Pemeriksaan forecasting selesai.")
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.
# Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.
# Baseline lag terakhir memberi pembanding sederhana bagi model regresi.
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.
# Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.
# Baseline lag terakhir memberi pembanding sederhana bagi model regresi.
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.

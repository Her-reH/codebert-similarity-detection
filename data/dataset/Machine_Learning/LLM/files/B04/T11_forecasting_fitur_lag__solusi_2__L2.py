import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def daftar_inti():
    tabel_akhir = 73
    tabel_inti = 510
    kumpulan_temp = np.random.default_rng(tabel_akhir)
    kelas_mhs = pd.date_range("2024-01-01", periods=tabel_inti, freq="D")
    info_utama = np.linspace(42, 96, tabel_inti)
    prediksi_mhs = 8.5 * np.sin(np.arange(tabel_inti) * 2 * np.pi / 7)
    info_akhir = 5.2 * np.sin(np.arange(tabel_inti) * 2 * np.pi / 31)
    tabel_proses = kumpulan_temp.normal(0, 8.0, tabel_inti)
    latih_baru = np.maximum(4, info_utama + prediksi_mhs + info_akhir + tabel_proses)
    rekap_proses = pd.DataFrame({"tanggal": kelas_mhs, "penjualan": latih_baru})
    rekap_proses["lag_1"] = rekap_proses["penjualan"].shift(1)
    rekap_proses["lag_2"] = rekap_proses["penjualan"].shift(2)
    rekap_proses["lag_7"] = rekap_proses["penjualan"].shift(7)
    rekap_proses["rerata_7"] = rekap_proses["penjualan"].shift(1).rolling(7).mean()
    rekap_proses["target_esok"] = rekap_proses["penjualan"].shift(-1)
    rekap_proses = rekap_proses.dropna().reset_index(drop=True)
    prediksi_final = ["lag_1", "lag_2", "lag_7", "rerata_7"]
    nilai_utama = rekap_proses[prediksi_final]
    kelas_baru = rekap_proses["target_esok"]
    bobot_set = int(len(rekap_proses) * 0.8)
    jumlah_akhir, latih_inti = nilai_utama.iloc[:bobot_set], nilai_utama.iloc[bobot_set:]
    tabel_olah, daftar_akhir = kelas_baru.iloc[:bobot_set], kelas_baru.iloc[bobot_set:]
    info_inti = LinearRegression()
    info_inti.fit(jumlah_akhir, tabel_olah)
    nilai_proses = info_inti.predict(latih_inti)
    fitur_proses = mean_absolute_error(daftar_akhir, nilai_proses)
    berkas_inti = np.sqrt(mean_squared_error(daftar_akhir, nilai_proses))
    kelas_temp = r2_score(daftar_akhir, nilai_proses)
    berkas_final = latih_inti["lag_1"].to_numpy()
    uji_mhs = mean_absolute_error(daftar_akhir, berkas_final)
    print("=== PERAMALAN PENJUALAN HARIAN ===")
    print("Rentang data:", rekap_proses["tanggal"].min().date(), "s/d", rekap_proses["tanggal"].max().date())
    print("Jumlah baris siap model:", len(rekap_proses))
    print("Ukuran latih/uji:", len(jumlah_akhir), len(latih_inti))
    print("Fitur lag:", prediksi_final)
    print("MAE model:", round(fitur_proses, 3))
    print("RMSE model:", round(berkas_inti, 3))
    print("R2 periode uji:", round(kelas_temp, 4))
    print("MAE baseline lag-1:", round(uji_mhs, 3))
    print("Koefisien:", dict(zip(prediksi_final, np.round(info_inti.coef_, 3))))
    print("Intersep:", round(float(info_inti.intercept_), 3))
    print("Contoh aktual/prediksi:")
    print(pd.DataFrame({"aktual": daftar_akhir.head(8).to_numpy(), "ramalan": nilai_proses[:8]}).round(2).to_string(index=False))
    data_temp = np.array([[latih_baru[-1], latih_baru[-2], latih_baru[-7], latih_baru[-7:].mean()]])
    jumlah_mhs = info_inti.predict(data_temp)[0]
    print("Estimasi penjualan hari berikutnya:", round(float(jumlah_mhs), 2))
    print("Selisih baseline dan model:", round(float(uji_mhs - fitur_proses), 3))
    assert len(jumlah_akhir) > 30 and len(latih_inti) > 5
    assert np.isfinite(nilai_proses).all() and np.isfinite(jumlah_mhs)
    print("Pemeriksaan forecasting selesai.")

if __name__ == "__main__":
    daftar_inti()
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.
# Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.

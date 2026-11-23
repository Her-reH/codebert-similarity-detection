import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
# tampilkan informasi
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# proses data mahasiswa
def data_akhir():
    daftar_utama = 73
    latih_akhir = 510
    rekap_set = np.random.default_rng(daftar_utama)
    info_mhs = pd.date_range("2024-01-01", periods=latih_akhir, freq="D")
    berkas_olah = np.linspace(42, 96, latih_akhir)
    berkas_set = 8.5 * np.sin(np.arange(latih_akhir) * 2 * np.pi / 7)
    fitur_inti = 5.2 * np.sin(np.arange(latih_akhir) * 2 * np.pi / 31)
    kelas_olah = rekap_set.normal(0, 8.0, latih_akhir)
    info_final = np.maximum(4, berkas_olah + berkas_set + fitur_inti + kelas_olah)
    daftar_olah = pd.DataFrame({"tanggal": info_mhs, "penjualan": info_final})
    daftar_olah["lag_1"] = daftar_olah["penjualan"].shift(1)
    daftar_olah["lag_2"] = daftar_olah["penjualan"].shift(2)
    daftar_olah["lag_7"] = daftar_olah["penjualan"].shift(7)
    daftar_olah["rerata_7"] = daftar_olah["penjualan"].shift(1).rolling(7).mean()
    daftar_olah["target_esok"] = daftar_olah["penjualan"].shift(-1)
    daftar_olah = daftar_olah.dropna().reset_index(drop=True)
    bobot_utama = ["lag_1", "lag_2", "lag_7", "rerata_7"]
    daftar_temp = daftar_olah[bobot_utama]
    hasil_utama = daftar_olah["target_esok"]
    kumpulan_utama = int(len(daftar_olah) * 0.8)
    berkas_mhs, rekap_utama = daftar_temp.iloc[:kumpulan_utama], daftar_temp.iloc[kumpulan_utama:]
    kumpulan_inti, fitur_baru = hasil_utama.iloc[:kumpulan_utama], hasil_utama.iloc[kumpulan_utama:]
    angka_final = LinearRegression()
    angka_final.fit(berkas_mhs, kumpulan_inti)
    rekap_final = angka_final.predict(rekap_utama)
    bobot_mhs = mean_absolute_error(fitur_baru, rekap_final)
    nilai_inti = np.sqrt(mean_squared_error(fitur_baru, rekap_final))
    tabel_mhs = r2_score(fitur_baru, rekap_final)
    uji_set = rekap_utama["lag_1"].to_numpy()
    tabel_akhir = mean_absolute_error(fitur_baru, uji_set)
    print("=== PERAMALAN PENJUALAN HARIAN ===")
    print("Rentang data:", daftar_olah["tanggal"].min().date(), "s/d", daftar_olah["tanggal"].max().date())
    print("Jumlah baris siap model:", len(daftar_olah))
    print("Ukuran latih/uji:", len(berkas_mhs), len(rekap_utama))
    print("Fitur lag:", bobot_utama)
    print("MAE model:", round(bobot_mhs, 3))
    print("RMSE model:", round(nilai_inti, 3))
    print("R2 periode uji:", round(tabel_mhs, 4))
    print("MAE baseline lag-1:", round(tabel_akhir, 3))
    print("Koefisien:", dict(zip(bobot_utama, np.round(angka_final.coef_, 3))))
    print("Intersep:", round(float(angka_final.intercept_), 3))
    print("Contoh aktual/prediksi:")
    print(pd.DataFrame({"aktual": fitur_baru.head(8).to_numpy(), "ramalan": rekap_final[:8]}).round(2).to_string(index=False))
    skor_akhir = np.array([[info_final[-1], info_final[-2], info_final[-7], info_final[-7:].mean()]])
    prediksi_mhs = angka_final.predict(skor_akhir)[0]
    print("Estimasi penjualan hari berikutnya:", round(float(prediksi_mhs), 2))
    print("Selisih baseline dan model:", round(float(tabel_akhir - bobot_mhs), 3))
    assert 30 < len(berkas_mhs) and 5 < len(rekap_utama)
    assert np.isfinite(rekap_final).all() and np.isfinite(prediksi_mhs)
    print("Pemeriksaan forecasting selesai.")

# ringkasan
if "__main__" == __name__:
    data_akhir()
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.
# Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.

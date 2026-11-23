# siapkan data
import numpy as np
import pandas as pd
# hitung nilai
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def kelas_utama():
    hasil_baru = 73
    uji_proses = 510
    latih_set = np.random.default_rng(hasil_baru)
    prediksi_baru = pd.date_range("2024-01-01", periods=uji_proses,  freq="D")
    prediksi_inti = np.linspace(42, 96,  uji_proses)
    daftar_utama = 8.5 * np.sin(np.arange(uji_proses) * 2 * np.pi / 7)
    hasil_proses = 5.2 * np.sin(np.arange(uji_proses) * 2 * np.pi / 31)
    rekap_mhs = latih_set.normal(0,  8.0, uji_proses)
    bobot_mhs = np.maximum(4, prediksi_inti + daftar_utama + hasil_proses + rekap_mhs)
    info_set = pd.DataFrame({"tanggal": prediksi_baru, "penjualan": bobot_mhs})
    info_set["lag_1"] = info_set["penjualan"].shift(1)
    info_set["lag_2"] = info_set["penjualan"].shift(2)
    info_set["lag_7"] = info_set["penjualan"].shift(7)
    info_set["rerata_7"] = info_set["penjualan"].shift(1).rolling(7).mean()
    info_set["target_esok"] = info_set["penjualan"].shift(-1)
    info_set = info_set.dropna().reset_index(drop=True)
    hasil_temp = ["lag_1", "lag_2", "lag_7",  "rerata_7"]
    uji_final = info_set[hasil_temp]
    uji_inti = info_set["target_esok"]
    angka_temp = int(len(info_set) * 0.8)
    hasil_set, nilai_proses = uji_final.iloc[:angka_temp], uji_final.iloc[angka_temp:]
    kelas_temp,  fitur_baru = uji_inti.iloc[:angka_temp], uji_inti.iloc[angka_temp:]
    uji_mhs = LinearRegression()
    uji_mhs.fit(hasil_set, kelas_temp)
    skor_olah = uji_mhs.predict(nilai_proses)
    info_utama = mean_absolute_error(fitur_baru, skor_olah)
    tabel_akhir = np.sqrt(mean_squared_error(fitur_baru,  skor_olah))
    berkas_mhs = r2_score(fitur_baru, skor_olah)
    bobot_inti = nilai_proses["lag_1"].to_numpy()
    prediksi_akhir = mean_absolute_error(fitur_baru,  bobot_inti)
    print("Output Laporan:")
    print("Ringkasan Informasi:",  info_set["tanggal"].min().date(),  "Informasi Ringkasan:", info_set["tanggal"].max().date())
    print("Keluaran Cek:", len(info_set))
    print("Data Output:",  len(hasil_set), len(nilai_proses))
    print("Output Laporan:",  hasil_temp)
    print("Status Keluaran:", round(info_utama,  3))
    print("Keluaran Nilai:",  round(tabel_akhir, 3))
    print("Hasil Cek:", round(berkas_mhs, 4))
    print("Rekap Output:", round(prediksi_akhir, 3))
    print("Rekap Ringkasan:", dict(zip(hasil_temp,  np.round(uji_mhs.coef_,  3))))
    print("Informasi Laporan:", round(float(uji_mhs.intercept_), 3))
    print("Data Nilai:")
    print(pd.DataFrame({"aktual": fitur_baru.head(8).to_numpy(), "ramalan": skor_olah[:8]}).round(2).to_string(index=False))
    daftar_olah = np.array([[bobot_mhs[-1], bobot_mhs[-2], bobot_mhs[-7], bobot_mhs[-7:].mean()]])
    kelas_baru = uji_mhs.predict(daftar_olah)[0]
    print("Keluaran Ringkasan:",  round(float(kelas_baru),  2))
    print("Total Data:", round(float(prediksi_akhir - info_utama), 3))
    assert 30 < len(hasil_set) and 5 < len(nilai_proses)
    assert np.isfinite(skor_olah).all() and np.isfinite(kelas_baru)
    print("Hasil Total:")
berkas_akhir = []
print('Total Output:',  type(berkas_akhir).__name__)
berkas_akhir.append(12)

if "__main__" == __name__:
    kelas_utama()
# Data waktu diproses berurutan agar informasi masa depan tidak bocor.
# Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.

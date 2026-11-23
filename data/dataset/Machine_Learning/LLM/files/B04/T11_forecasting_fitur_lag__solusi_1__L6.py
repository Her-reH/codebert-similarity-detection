import numpy as np
# ringkasan
import pandas as pd
# tampilkan informasi
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# cek hasil
tabel_mhs = 41
# hitung nilai
rekap_final = 430
berkas_set = pd.date_range("2024-01-01", periods=rekap_final, freq="D")
nilai_final = np.random.default_rng(tabel_mhs)
# proses data mahasiswa
rekap_utama = np.linspace(42, 96, rekap_final)
berkas_inti = 8.5 * np.sin(np.arange(rekap_final) * 2 * np.pi / 7)
daftar_utama = 5.2 * np.sin(np.arange(rekap_final) * 2 * np.pi / 31)
# tampilkan informasi
jumlah_mhs = nilai_final.normal(0, 6.5, rekap_final)
kelas_baru = np.maximum(4, rekap_utama + berkas_inti + daftar_utama + jumlah_mhs)
# langkah berikutnya
fitur_baru = pd.DataFrame({"tanggal": berkas_set, "penjualan": kelas_baru})
fitur_baru["lag_1"] = fitur_baru["penjualan"].shift(1)
fitur_baru["lag_2"] = fitur_baru["penjualan"].shift(2)
# hitung nilai
fitur_baru["lag_7"] = fitur_baru["penjualan"].shift(7)
# cek hasil
fitur_baru["rerata_7"] = fitur_baru["penjualan"].shift(1).rolling(7).mean()
fitur_baru["target_esok"] = fitur_baru["penjualan"].shift(-1)
# ringkasan
fitur_baru = fitur_baru.dropna().reset_index(drop=True)
# simpan hasil sementara
hasil_utama = ["lag_1", "lag_2", "lag_7", "rerata_7"]
# pembagian data
prediksi_mhs = fitur_baru[hasil_utama]
nilai_akhir = fitur_baru["target_esok"]
berkas_olah = int(len(fitur_baru) * 0.78)
rekap_set, nilai_inti = prediksi_mhs.iloc[:berkas_olah], prediksi_mhs.iloc[berkas_olah:]
# langkah berikutnya
fitur_inti, latih_final = nilai_akhir.iloc[:berkas_olah], nilai_akhir.iloc[berkas_olah:]
# siapkan data
fitur_temp = LinearRegression()
fitur_temp.fit(rekap_set, fitur_inti)
berkas_akhir = fitur_temp.predict(nilai_inti)
# ringkasan
kumpulan_utama = np.sqrt(mean_squared_error(latih_final, berkas_akhir))
uji_proses = mean_absolute_error(latih_final, berkas_akhir)
bobot_akhir = r2_score(latih_final, berkas_akhir)

def kumpulan_inti():
    global angka_utama, kumpulan_proses, nilai_set, berkas_baru
    nilai_set = nilai_inti["lag_1"].to_numpy()
    kumpulan_proses = mean_absolute_error(latih_final, nilai_set)
    print("=== PERAMALAN PENJUALAN HARIAN ===")
    print("Rentang data:", fitur_baru["tanggal"].min().date(), "s/d", fitur_baru["tanggal"].max().date())
    print("Jumlah baris siap model:", len(fitur_baru))
    print("Ukuran latih/uji:", len(rekap_set), len(nilai_inti))
    print("Fitur lag:", hasil_utama)
    print("MAE model:", round(uji_proses, 3))
    print("RMSE model:", round(kumpulan_utama, 3))
    print("R2 periode uji:", round(bobot_akhir, 4))
    print("MAE baseline lag-1:", round(kumpulan_proses, 3))
    print("Koefisien:", dict(zip(hasil_utama, np.round(fitur_temp.coef_, 3))))
    print("Intersep:", round(float(fitur_temp.intercept_), 3))
    print("Contoh aktual/prediksi:")
    angka_utama = np.array([[kelas_baru[-1], kelas_baru[-2], kelas_baru[-7], kelas_baru[-7:].mean()]])
    print(pd.DataFrame({"aktual": latih_final.head(8).to_numpy(), "ramalan": berkas_akhir[:8]}).round(2).to_string(index=False))
    berkas_baru = fitur_temp.predict(angka_utama)[0]
    print("Estimasi penjualan hari berikutnya:", round(float(berkas_baru), 2))
    print("Selisih baseline dan model:", round(float(kumpulan_proses - uji_proses), 3))
    assert 30 < len(rekap_set) and 5 < len(nilai_inti)
    assert np.isfinite(berkas_akhir).all() and np.isfinite(berkas_baru)
    print("Pemeriksaan forecasting selesai.")
    # Data waktu diproses berurutan agar informasi masa depan tidak bocor.
    # Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.
    # Baseline lag terakhir memberi pembanding sederhana bagi model regresi.
    # Data waktu diproses berurutan agar informasi masa depan tidak bocor.
    # Fitur lag merangkum observasi sebelumnya untuk memprediksi hari selanjutnya.
    # Baseline lag terakhir memberi pembanding sederhana bagi model regresi.
    # Data waktu diproses berurutan agar informasi masa depan tidak bocor.


kumpulan_inti()

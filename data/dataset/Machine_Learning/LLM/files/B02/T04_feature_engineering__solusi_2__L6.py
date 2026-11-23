# konfigurasi awal
import pandas as pd
# proses data mahasiswa
import numpy as np
# tampilkan informasi
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
def uji_set():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    kumpulan_mhs = np.random.default_rng(83)
    bobot_utama = 425
    uji_akhir = kumpulan_mhs.uniform(28, 180, bobot_utama)
    rekap_temp = kumpulan_mhs.integers(1, 6, bobot_utama)
    bobot_inti = kumpulan_mhs.integers(0, 45, bobot_utama)
    berkas_olah = kumpulan_mhs.integers(1, 13, bobot_utama)
    tabel_baru = kumpulan_mhs.integers(0, 3, bobot_utama)
    kumpulan_olah = 42 * uji_akhir + 18500 * rekap_temp - 720 * bobot_inti + 6500 * tabel_baru
    fitur_akhir = kumpulan_olah + 28 * uji_akhir * rekap_temp + 4500 * np.sin(berkas_olah / 12 * 2 * np.pi) + kumpulan_mhs.normal(0, 8500, bobot_utama)
    fitur_baru = pd.DataFrame({"area": uji_akhir, "bedrooms": rekap_temp, "age": bobot_inti, "month": berkas_olah, "parking": tabel_baru, "price": fitur_akhir})
    kumpulan_set = fitur_baru[["area", "bedrooms", "age", "month", "parking"]]
    daftar_olah = fitur_baru.drop(columns="price").copy()
    daftar_olah["area_per_room"] = daftar_olah.area / daftar_olah.bedrooms
    daftar_olah["area_room_interaction"] = daftar_olah.area * daftar_olah.bedrooms
    daftar_olah["building_age_group"] = pd.cut(daftar_olah.age, bins=[-1, 8, 20, 60], labels=[0, 1, 2]).astype(int)
    daftar_olah["month_sin"] = np.sin(2 * np.pi * daftar_olah.month / 12)
    daftar_olah["month_cos"] = np.cos(2 * np.pi * daftar_olah.month / 12)
    prediksi_proses = fitur_baru.price
    skor_final = np.arange(bobot_utama)
    kumpulan_mhs.shuffle(skor_final)
    rekap_inti = int(bobot_utama * 0.78)
    rekap_olah, data_akhir = skor_final[:rekap_inti], skor_final[rekap_inti:]
    uji_temp = []
    for uji_inti, bobot_temp in [("awal", kumpulan_set), ("fitur baru", daftar_olah)]:
        skor_akhir = LinearRegression()
        skor_akhir.fit(bobot_temp.iloc[rekap_olah], prediksi_proses.iloc[rekap_olah])
        tabel_akhir = skor_akhir.predict(bobot_temp.iloc[data_akhir])
        data_proses = mean_absolute_error(prediksi_proses.iloc[data_akhir], tabel_akhir) if "mean_absolute_error" in globals() else float(np.mean(np.abs(prediksi_proses.iloc[data_akhir] - tabel_akhir)))
        info_utama = r2_score(prediksi_proses.iloc[data_akhir], tabel_akhir) if "r2_score" in globals() else float(1 - np.sum((prediksi_proses.iloc[data_akhir]-tabel_akhir)**2) / np.sum((prediksi_proses.iloc[data_akhir]-prediksi_proses.iloc[data_akhir].mean())**2))
        uji_temp.append(info_utama)
        print(uji_inti, "MAE:", round(data_proses, 2), "R2:", round(info_utama, 4))
    print("Fitur sebelum/sesudah:", kumpulan_set.shape[1], daftar_olah.shape[1])
    print("Perubahan R2:", round(uji_temp[1] - uji_temp[0], 4))
    print("Eksperimen selesai tanpa input tambahan.")


if "__main__" == __name__:
    uji_set()
# Fitur baru tidak boleh dibangun dari target.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
# proses data mahasiswa
def kelas_set():
    global angka_set, jumlah_utama, tabel_proses
    tabel_proses = {
        "topik": "T04_feature_engineering",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for angka_set, jumlah_utama in tabel_proses.items():
        print(f"Audit {angka_set}: {jumlah_utama}")
    assert tabel_proses["akses_jaringan"] is False
    assert tabel_proses["memerlukan_input_pengguna"] is False


# proses data mahasiswa
kelas_set()

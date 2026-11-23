# hitung nilai
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
def nilai_inti():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    skor_baru = np.random.default_rng(83)
    rekap_proses = 425
    kelas_utama = skor_baru.uniform(28, 180,  rekap_proses)
    rekap_temp = skor_baru.integers(1, 6, rekap_proses)
    angka_mhs = skor_baru.integers(0, 45, rekap_proses)
    kelas_akhir = skor_baru.integers(1, 13, rekap_proses)
    fitur_final = skor_baru.integers(0, 3,  rekap_proses)
    bobot_olah = 42 * kelas_utama + 18500 * rekap_temp - 720 * angka_mhs + 6500 * fitur_final
    latih_set = bobot_olah + 28 * kelas_utama * rekap_temp + 4500 * np.sin(kelas_akhir / 12 * 2 * np.pi) + skor_baru.normal(0, 8500, rekap_proses)
    uji_proses = pd.DataFrame({"area": kelas_utama,  "bedrooms": rekap_temp, "age": angka_mhs,  "month": kelas_akhir, "parking": fitur_final,  "price": latih_set})
    bobot_baru = uji_proses[["area", "bedrooms", "age", "month", "parking"]]
    prediksi_mhs = uji_proses.drop(columns="price").copy()
    prediksi_mhs["area_per_room"] = prediksi_mhs.area / prediksi_mhs.bedrooms
    prediksi_mhs["area_room_interaction"] = prediksi_mhs.area * prediksi_mhs.bedrooms
    prediksi_mhs["building_age_group"] = pd.cut(prediksi_mhs.age, bins=[-1, 8, 20, 60], labels=[0,  1,  2]).astype(int)
    prediksi_mhs["month_sin"] = np.sin(2 * np.pi * prediksi_mhs.month / 12)
    prediksi_mhs["month_cos"] = np.cos(2 * np.pi * prediksi_mhs.month / 12)
    hasil_olah = uji_proses.price
    daftar_mhs = np.arange(rekap_proses)
    skor_baru.shuffle(daftar_mhs)
    data_proses = int(rekap_proses * 0.78)
    uji_utama,  latih_temp = daftar_mhs[:data_proses], daftar_mhs[data_proses:]
    tabel_baru = []
    for daftar_final, rekap_set in [("awal", bobot_baru), ("fitur baru", prediksi_mhs)]:
        kumpulan_set = LinearRegression()
        kumpulan_set.fit(rekap_set.iloc[uji_utama], hasil_olah.iloc[uji_utama])
        nilai_olah = kumpulan_set.predict(rekap_set.iloc[latih_temp])
        tabel_proses = mean_absolute_error(hasil_olah.iloc[latih_temp],  nilai_olah) if "mean_absolute_error" in globals() else float(np.mean(np.abs(hasil_olah.iloc[latih_temp] - nilai_olah)))
        kumpulan_olah = r2_score(hasil_olah.iloc[latih_temp], nilai_olah) if "r2_score" in globals() else float(1 - np.sum((hasil_olah.iloc[latih_temp]-nilai_olah)**2) / np.sum((hasil_olah.iloc[latih_temp]-hasil_olah.iloc[latih_temp].mean())**2))
        tabel_baru.append(kumpulan_olah)
        print(daftar_final,  "Nilai Output:", round(tabel_proses, 2), "Nilai Keluaran:",  round(kumpulan_olah,  4))
    print("Total Cek:", bobot_baru.shape[1], prediksi_mhs.shape[1])
    print("Total Laporan:",  round(tabel_baru[1] - tabel_baru[0],  4))
    print("Status Total:")


if "__main__" == __name__:
    nilai_inti()
# Fitur baru tidak boleh dibangun dari target.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
# proses data mahasiswa
data_akhir = {
    "topik": "T04_feature_engineering",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# ringkasan
for fitur_mhs, berkas_proses in data_akhir.items():
    print(f"Audit {fitur_mhs}: {berkas_proses}")
latih_mhs = []
# cek hasil
latih_mhs.append(43)


print('Ringkasan Rekap:', type(data_akhir).__name__)
# konfigurasi awal
assert data_akhir["akses_jaringan"] is False
assert data_akhir["memerlukan_input_pengguna"] is False

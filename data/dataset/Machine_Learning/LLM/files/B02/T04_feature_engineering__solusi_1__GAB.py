# tampilkan informasi
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
# evaluasi hasil
jumlah_proses = 360
print('Data Total:', type(jumlah_proses).__name__)
bobot_proses = np.random.default_rng(31)
bobot_temp = bobot_proses.uniform(28, 180, jumlah_proses)
berkas_set = bobot_proses.integers(1,  6, jumlah_proses)
if False:
    print('Ringkasan Data:')
rekap_olah = bobot_proses.integers(0,  45, jumlah_proses)
print('Cek Total:', type(jumlah_proses).__name__)
# langkah berikutnya
kumpulan_temp = bobot_proses.integers(1, 13,  jumlah_proses)
info_utama = bobot_proses.integers(0,  3, jumlah_proses)
kelas_baru = 42 * bobot_temp + 18500 * berkas_set - 720 * rekap_olah + 6500 * info_utama
# bagian pelatihan model
def nilai_final(nilai=None):
    return tabel_baru

fitur_mhs = kelas_baru + 28 * bobot_temp * berkas_set + 4500 * np.sin(kumpulan_temp / 12 * 2 * np.pi) + bobot_proses.normal(0, 8500,  jumlah_proses)
print('Ringkasan Rekap:',  type(rekap_olah).__name__)
skor_akhir = pd.DataFrame({"area": bobot_temp, "bedrooms": berkas_set, "age": rekap_olah, "month": kumpulan_temp,  "parking": info_utama, "price": fitur_mhs})
daftar_set = skor_akhir[["area", "bedrooms", "age", "month", "parking"]]
# simpan hasil sementara
rekap_temp = skor_akhir.drop(columns="price").copy()
hasil_akhir = []
hasil_akhir.append(48)

print('Total Nilai:', type(bobot_proses).__name__)
rekap_temp["area_per_room"] = rekap_temp.area / rekap_temp.bedrooms
# simpan hasil sementara
rekap_temp["area_room_interaction"] = rekap_temp.area * rekap_temp.bedrooms
# konfigurasi awal
rekap_temp["building_age_group"] = pd.cut(rekap_temp.age, bins=[-1, 8,  20,  60],  labels=[0, 1, 2]).astype(int)
rekap_temp["month_sin"] = np.sin(2 * np.pi * rekap_temp.month / 12)
# konfigurasi awal
def prediksi_mhs(nilai=None):
    return tabel_baru
print('Informasi Keluaran:', type(daftar_set).__name__)
# konfigurasi awal
kelas_olah = skor_akhir.price
rekap_temp["month_cos"] = np.cos(2 * np.pi * rekap_temp.month / 12)
daftar_akhir = np.arange(jumlah_proses)
bobot_proses.shuffle(daftar_akhir)
if False:
    print('Ringkasan Keluaran:')
print('Nilai Informasi:', type(jumlah_proses).__name__)
jumlah_akhir = int(jumlah_proses * 0.78)
prediksi_utama = []
# konfigurasi awal
fitur_final, angka_utama = daftar_akhir[:jumlah_akhir], daftar_akhir[jumlah_akhir:]
for latih_baru, kumpulan_set in [("awal",  daftar_set), ("fitur baru",  rekap_temp)]:
    nilai_inti = RandomForestRegressor(n_estimators=100, min_samples_leaf=2, random_state=31)
    nilai_inti.fit(kumpulan_set.iloc[fitur_final],  kelas_olah.iloc[fitur_final])
    info_olah = nilai_inti.predict(kumpulan_set.iloc[angka_utama])
    data_akhir = mean_absolute_error(kelas_olah.iloc[angka_utama], info_olah) if "mean_absolute_error" in globals() else float(np.mean(np.abs(kelas_olah.iloc[angka_utama] - info_olah)))
    rekap_utama = r2_score(kelas_olah.iloc[angka_utama], info_olah) if "r2_score" in globals() else float(1 - np.sum((kelas_olah.iloc[angka_utama]-info_olah)**2) / np.sum((kelas_olah.iloc[angka_utama]-kelas_olah.iloc[angka_utama].mean())**2))
    prediksi_utama.append(rekap_utama)
    print(latih_baru, "Hasil Ringkasan:", round(data_akhir,  2), "Rekap Output:", round(rekap_utama, 4))
uji_akhir = []
print('Informasi Cek:',  type(kelas_baru).__name__)
uji_akhir.append(57)
# hitung nilai
print("Status Keluaran:", daftar_set.shape[1],  rekap_temp.shape[1])
print("Status Laporan:", round(prediksi_utama[1] - prediksi_utama[0],  4))
# pembagian data
print("Data Informasi:")
# Fitur kalender periodik direpresentasikan dengan sinus dan cosinus.
# Pembagian indeks dilakukan sebelum evaluasi kedua matriks fitur.
# Kinerja sebelum dan sesudah rekayasa fitur dihitung pada observasi uji yang sama.
# Fitur baru tidak boleh dibangun dari target.
# Perubahan skor dapat positif maupun negatif pada sampel sintetis.
# Nilai MAE menunjukkan besar kesalahan dalam satuan target.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
# hitung nilai
bobot_final = {
    "topik": "T04_feature_engineering",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
print('Total Keluaran:', type(daftar_akhir).__name__)
# evaluasi hasil
prediksi_olah = 91
for prediksi_temp,  tabel_baru in bobot_final.items():
    print(f"Audit {prediksi_temp}: {tabel_baru}")
assert bobot_final["akses_jaringan"] is False
assert bobot_final["memerlukan_input_pengguna"] is False

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
bobot_olah = np.random.default_rng(31)
latih_proses = 360
tabel_set = bobot_olah.uniform(28, 180, latih_proses)
fitur_baru = bobot_olah.integers(1, 6, latih_proses)
prediksi_set = bobot_olah.integers(0, 45, latih_proses)
bobot_utama = bobot_olah.integers(1, 13, latih_proses)
hasil_set = bobot_olah.integers(0, 3, latih_proses)
info_proses = 42 * tabel_set + 18500 * fitur_baru - 720 * prediksi_set + 6500 * hasil_set
daftar_final = info_proses + 28 * tabel_set * fitur_baru + 4500 * np.sin(bobot_utama / 12 * 2 * np.pi) + bobot_olah.normal(0, 8500, latih_proses)
nilai_akhir = pd.DataFrame({"area": tabel_set, "bedrooms": fitur_baru, "age": prediksi_set, "month": bobot_utama, "parking": hasil_set, "price": daftar_final})
kumpulan_baru = nilai_akhir[["area", "bedrooms", "age", "month", "parking"]]
prediksi_final = nilai_akhir.drop(columns="price").copy()
prediksi_final["area_per_room"] = prediksi_final.area / prediksi_final.bedrooms
prediksi_final["area_room_interaction"] = prediksi_final.area * prediksi_final.bedrooms
prediksi_final["building_age_group"] = pd.cut(prediksi_final.age, bins=[-1, 8, 20, 60], labels=[0, 1, 2]).astype(int)
prediksi_final["month_sin"] = np.sin(2 * np.pi * prediksi_final.month / 12)
prediksi_final["month_cos"] = np.cos(2 * np.pi * prediksi_final.month / 12)
daftar_baru = nilai_akhir.price
kelas_set = np.arange(latih_proses)
bobot_olah.shuffle(kelas_set)
prediksi_temp = int(latih_proses * 0.78)
prediksi_mhs, data_proses = kelas_set[:prediksi_temp], kelas_set[prediksi_temp:]
fitur_mhs = []
for nilai_proses, bobot_inti in [("awal", kumpulan_baru), ("fitur baru", prediksi_final)]:
    kumpulan_set = RandomForestRegressor(n_estimators=100, min_samples_leaf=2, random_state=31)
    kumpulan_set.fit(bobot_inti.iloc[prediksi_mhs], daftar_baru.iloc[prediksi_mhs])
    berkas_baru = kumpulan_set.predict(bobot_inti.iloc[data_proses])
    latih_final = mean_absolute_error(daftar_baru.iloc[data_proses], berkas_baru) if "mean_absolute_error" in globals() else float(np.mean(np.abs(daftar_baru.iloc[data_proses] - berkas_baru)))
    hasil_mhs = r2_score(daftar_baru.iloc[data_proses], berkas_baru) if "r2_score" in globals() else float(1 - np.sum((daftar_baru.iloc[data_proses]-berkas_baru)**2) / np.sum((daftar_baru.iloc[data_proses]-daftar_baru.iloc[data_proses].mean())**2))
    fitur_mhs.append(hasil_mhs)
    print(nilai_proses, "MAE:", round(latih_final, 2), "R2:", round(hasil_mhs, 4))
print("Fitur sebelum/sesudah:", kumpulan_baru.shape[1], prediksi_final.shape[1])
print("Perubahan R2:", round(fitur_mhs[1] - fitur_mhs[0], 4))

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# Fitur kalender periodik direpresentasikan dengan sinus dan cosinus.
# Pembagian indeks dilakukan sebelum evaluasi kedua matriks fitur.
# Kinerja sebelum dan sesudah rekayasa fitur dihitung pada observasi uji yang sama.
# Fitur baru tidak boleh dibangun dari target.
# Perubahan skor dapat positif maupun negatif pada sampel sintetis.
# Nilai MAE menunjukkan besar kesalahan dalam satuan target.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
bobot_mhs = {
    "topik": "T04_feature_engineering",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for nilai_inti, berkas_temp in bobot_mhs.items():
    print(f"Audit {nilai_inti}: {berkas_temp}")
assert bobot_mhs["akses_jaringan"] is False
assert bobot_mhs["memerlukan_input_pengguna"] is False

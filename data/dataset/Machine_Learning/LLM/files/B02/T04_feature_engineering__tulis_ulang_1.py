# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
ulang_1_19 = np.random.default_rng(31)
ulang_1_07 = 360
ulang_1_04 = ulang_1_19.uniform(28, 180, ulang_1_07)
ulang_1_06 = ulang_1_19.integers(1, 6, ulang_1_07)
ulang_1_03 = ulang_1_19.integers(0, 45, ulang_1_07)
ulang_1_15 = ulang_1_19.integers(1, 13, ulang_1_07)
ulang_1_16 = ulang_1_19.integers(0, 3, ulang_1_07)
ulang_1_05 = 42 * ulang_1_04 + 18500 * ulang_1_06 - 720 * ulang_1_03 + 6500 * ulang_1_16
ulang_1_17 = ulang_1_05 + 28 * ulang_1_04 * ulang_1_06 + 4500 * np.sin(ulang_1_15 / 12 * 2 * np.pi) + ulang_1_19.normal(0, 8500, ulang_1_07)
ulang_1_09 = pd.DataFrame({'area': ulang_1_04, 'bedrooms': ulang_1_06, 'age': ulang_1_03, 'month': ulang_1_15, 'parking': ulang_1_16, 'price': ulang_1_17})
ulang_1_02 = ulang_1_09[['area', 'bedrooms', 'age', 'month', 'parking']]
ulang_1_01 = ulang_1_09.drop(columns='price').copy()
ulang_1_01['area_per_room'] = ulang_1_01.area / ulang_1_01.bedrooms
ulang_1_01['area_room_interaction'] = ulang_1_01.area * ulang_1_01.bedrooms
ulang_1_01['building_age_group'] = pd.cut(ulang_1_01.age, bins=[-1, 8, 20, 60], labels=[0, 1, 2]).astype(int)
ulang_1_01['month_sin'] = np.sin(2 * np.pi * ulang_1_01.month / 12)
ulang_1_01['month_cos'] = np.cos(2 * np.pi * ulang_1_01.month / 12)
ulang_1_24 = ulang_1_09.price
ulang_1_11 = np.arange(ulang_1_07)
ulang_1_19.shuffle(ulang_1_11)
ulang_1_08 = int(ulang_1_07 * 0.78)
ulang_1_23, ulang_1_22 = (ulang_1_11[:ulang_1_08], ulang_1_11[ulang_1_08:])
ulang_1_21 = []
for ulang_1_12, ulang_1_14 in [('awal', ulang_1_02), ('fitur baru', ulang_1_01)]:
    ulang_1_18 = RandomForestRegressor(n_estimators=100, min_samples_leaf=2, random_state=31)
    ulang_1_18.fit(ulang_1_14.iloc[ulang_1_23], ulang_1_24.iloc[ulang_1_23])
    ulang_1_10 = ulang_1_18.predict(ulang_1_14.iloc[ulang_1_22])
    ulang_1_13 = mean_absolute_error(ulang_1_24.iloc[ulang_1_22], ulang_1_10) if 'mean_absolute_error' in globals() else float(np.mean(np.abs(ulang_1_24.iloc[ulang_1_22] - ulang_1_10)))
    ulang_1_20 = r2_score(ulang_1_24.iloc[ulang_1_22], ulang_1_10) if 'r2_score' in globals() else float(1 - np.sum((ulang_1_24.iloc[ulang_1_22] - ulang_1_10) ** 2) / np.sum((ulang_1_24.iloc[ulang_1_22] - ulang_1_24.iloc[ulang_1_22].mean()) ** 2))
    ulang_1_21.append(ulang_1_20)
    print(ulang_1_12, 'Alternatif: MAE:', round(ulang_1_13, 2), 'Alternatif: R2:', round(ulang_1_20, 4))
print('Alternatif: Fitur sebelum/sesudah:', ulang_1_02.shape[1], ulang_1_01.shape[1])
print('Alternatif: Perubahan R2:', round(ulang_1_21[1] - ulang_1_21[0], 4))
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
# Fitur kalender periodik direpresentasikan dengan sinus dan cosinus.
# Pembagian indeks dilakukan sebelum evaluasi kedua matriks fitur.
# Kinerja sebelum dan sesudah rekayasa fitur dihitung pada observasi uji yang sama.
# Fitur baru tidak boleh dibangun dari target.
# Perubahan skor dapat positif maupun negatif pada sampel sintetis.
# Nilai MAE menunjukkan besar kesalahan dalam satuan target.
# Matriks awal dan matriks fitur baru memakai indeks train-test identik untuk perbandingan yang adil.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T04_feature_engineering",
    "berkas": "tulis_ulang_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

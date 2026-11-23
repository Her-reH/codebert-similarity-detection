# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

def ulang_2_14():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_20 = np.random.default_rng(83)
    ulang_2_07 = 425
    ulang_2_04 = ulang_2_20.uniform(28, 180, ulang_2_07)
    ulang_2_06 = ulang_2_20.integers(1, 6, ulang_2_07)
    ulang_2_03 = ulang_2_20.integers(0, 45, ulang_2_07)
    ulang_2_16 = ulang_2_20.integers(1, 13, ulang_2_07)
    ulang_2_17 = ulang_2_20.integers(0, 3, ulang_2_07)
    ulang_2_05 = 42 * ulang_2_04 + 18500 * ulang_2_06 - 720 * ulang_2_03 + 6500 * ulang_2_17
    ulang_2_18 = ulang_2_05 + 28 * ulang_2_04 * ulang_2_06 + 4500 * np.sin(ulang_2_16 / 12 * 2 * np.pi) + ulang_2_20.normal(0, 8500, ulang_2_07)
    ulang_2_09 = pd.DataFrame({'area': ulang_2_04, 'bedrooms': ulang_2_06, 'age': ulang_2_03, 'month': ulang_2_16, 'parking': ulang_2_17, 'price': ulang_2_18})
    ulang_2_02 = ulang_2_09[['area', 'bedrooms', 'age', 'month', 'parking']]
    ulang_2_01 = ulang_2_09.drop(columns='price').copy()
    ulang_2_01['area_per_room'] = ulang_2_01.area / ulang_2_01.bedrooms
    ulang_2_01['area_room_interaction'] = ulang_2_01.area * ulang_2_01.bedrooms
    ulang_2_01['building_age_group'] = pd.cut(ulang_2_01.age, bins=[-1, 8, 20, 60], labels=[0, 1, 2]).astype(int)
    ulang_2_01['month_sin'] = np.sin(2 * np.pi * ulang_2_01.month / 12)
    ulang_2_01['month_cos'] = np.cos(2 * np.pi * ulang_2_01.month / 12)
    ulang_2_25 = ulang_2_09.price
    ulang_2_11 = np.arange(ulang_2_07)
    ulang_2_20.shuffle(ulang_2_11)
    ulang_2_08 = int(ulang_2_07 * 0.78)
    ulang_2_24, ulang_2_23 = (ulang_2_11[:ulang_2_08], ulang_2_11[ulang_2_08:])
    ulang_2_22 = []
    for ulang_2_12, ulang_2_15 in [('awal', ulang_2_02), ('fitur baru', ulang_2_01)]:
        ulang_2_19 = LinearRegression()
        ulang_2_19.fit(ulang_2_15.iloc[ulang_2_24], ulang_2_25.iloc[ulang_2_24])
        ulang_2_10 = ulang_2_19.predict(ulang_2_15.iloc[ulang_2_23])
        ulang_2_13 = mean_absolute_error(ulang_2_25.iloc[ulang_2_23], ulang_2_10) if 'mean_absolute_error' in globals() else float(np.mean(np.abs(ulang_2_25.iloc[ulang_2_23] - ulang_2_10)))
        ulang_2_21 = r2_score(ulang_2_25.iloc[ulang_2_23], ulang_2_10) if 'r2_score' in globals() else float(1 - np.sum((ulang_2_25.iloc[ulang_2_23] - ulang_2_10) ** 2) / np.sum((ulang_2_25.iloc[ulang_2_23] - ulang_2_25.iloc[ulang_2_23].mean()) ** 2))
        ulang_2_22.append(ulang_2_21)
        print(ulang_2_12, 'Alternatif: MAE:', round(ulang_2_13, 2), 'Alternatif: R2:', round(ulang_2_21, 4))
    print('Alternatif: Fitur sebelum/sesudah:', ulang_2_02.shape[1], ulang_2_01.shape[1])
    print('Alternatif: Perubahan R2:', round(ulang_2_22[1] - ulang_2_22[0], 4))
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_14()
# Fitur baru tidak boleh dibangun dari target.
# Matriks awal dan matriks fitur baru memakai indeks train-test identik untuk perbandingan yang adil.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T04_feature_engineering",
    "berkas": "tulis_ulang_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False

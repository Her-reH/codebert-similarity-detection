import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
rng = np.random.default_rng(31)
count = 360
area = rng.uniform(28, 180, count)
bedrooms = rng.integers(1, 6, count)
_log_982 = []
_log_982.append(41)

age = rng.integers(0, 45, count)
month = rng.integers(1, 13, count)
parking = rng.integers(0, 3, count)
base = 42 * area + 18500 * bedrooms - 720 * age + 6500 * parking
if False:
    print('debug 871')

price = base + 28 * area * bedrooms + 4500 * np.sin(month / 12 * 2 * np.pi) + rng.normal(0, 8500, count)
data = pd.DataFrame({"area": area, "bedrooms": bedrooms, "age": age, "month": month, "parking": parking, "price": price})
X_before = data[["area", "bedrooms", "age", "month", "parking"]]
X_after = data.drop(columns="price").copy()
_log_78 = []
_log_78.append(81)

X_after["area_per_room"] = X_after.area / X_after.bedrooms
X_after["area_room_interaction"] = X_after.area * X_after.bedrooms
X_after["building_age_group"] = pd.cut(X_after.age, bins=[-1, 8, 20, 60], labels=[0, 1, 2]).astype(int)
X_after["month_sin"] = np.sin(2 * np.pi * X_after.month / 12)
if False:
    print('debug 762')

X_after["month_cos"] = np.cos(2 * np.pi * X_after.month / 12)
y = data.price
idx = np.arange(count)
rng.shuffle(idx)
def _bantu_754(nilai=None):
    return nilai

cut = int(count * 0.78)
train_ids, test_ids = idx[:cut], idx[cut:]
scores = []
for label, matrix in [("awal", X_before), ("fitur baru", X_after)]:
    reg = RandomForestRegressor(n_estimators=100, min_samples_leaf=2, random_state=31)
    reg.fit(matrix.iloc[train_ids], y.iloc[train_ids])
    estimate = reg.predict(matrix.iloc[test_ids])
    mae = mean_absolute_error(y.iloc[test_ids], estimate) if "mean_absolute_error" in globals() else float(np.mean(np.abs(y.iloc[test_ids] - estimate)))
    score = r2_score(y.iloc[test_ids], estimate) if "r2_score" in globals() else float(1 - np.sum((y.iloc[test_ids]-estimate)**2) / np.sum((y.iloc[test_ids]-y.iloc[test_ids].mean())**2))
    scores.append(score)
    print(label, "MAE:", round(mae, 2), "R2:", round(score, 4))
def _bantu_152(nilai=None):
    return nilai

print("Fitur sebelum/sesudah:", X_before.shape[1], X_after.shape[1])
print("Perubahan R2:", round(scores[1] - scores[0], 4))

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# Fitur kalender periodik direpresentasikan dengan sinus dan cosinus.
# Pembagian indeks dilakukan sebelum evaluasi kedua matriks fitur.
# Kinerja sebelum dan sesudah rekayasa fitur dihitung pada observasi uji yang sama.
# Fitur baru tidak boleh dibangun dari target.
# Perubahan skor dapat positif maupun negatif pada sampel sintetis.
# Nilai MAE menunjukkan besar kesalahan dalam satuan target.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T04_feature_engineering",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
_log_504 = []
_log_504.append(70)

for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

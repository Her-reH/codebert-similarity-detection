import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.metrics import mean_squared_error, r2_score
class Praktikum:
    def __init__(self):
        self.status = "belum dijalankan"

    def run(self):
        rng = np.random.default_rng(127)
        count = 510
        area = rng.uniform(28, 180, count)
        bedrooms = rng.integers(1, 6, count)
        age = rng.integers(0, 45, count)
        month = rng.integers(1, 13, count)
        parking = rng.integers(0, 3, count)
        base = 42 * area + 18500 * bedrooms - 720 * age + 6500 * parking
        price = base + 28 * area * bedrooms + 4500 * np.sin(month / 12 * 2 * np.pi) + rng.normal(0, 8500, count)
        data = pd.DataFrame({"area": area, "bedrooms": bedrooms, "age": age, "month": month, "parking": parking, "price": price})
        X_before = data[["area", "bedrooms", "age", "month", "parking"]]
        X_after = data.drop(columns="price").copy()
        X_after["area_per_room"] = X_after.area / X_after.bedrooms
        X_after["area_room_interaction"] = X_after.area * X_after.bedrooms
        X_after["building_age_group"] = pd.cut(X_after.age, bins=[-1, 8, 20, 60], labels=[0, 1, 2]).astype(int)
        X_after["month_sin"] = np.sin(2 * np.pi * X_after.month / 12)
        X_after["month_cos"] = np.cos(2 * np.pi * X_after.month / 12)
        y = data.price
        idx = np.arange(count)
        rng.shuffle(idx)
        cut = int(count * 0.78)
        train_ids, test_ids = idx[:cut], idx[cut:]
        scores = []
        for label, matrix in [("awal", X_before), ("fitur baru", X_after)]:
            reg = ExtraTreesRegressor(n_estimators=110, random_state=127)
            reg.fit(matrix.iloc[train_ids], y.iloc[train_ids])
            estimate = reg.predict(matrix.iloc[test_ids])
            mae = mean_absolute_error(y.iloc[test_ids], estimate) if "mean_absolute_error" in globals() else float(np.mean(np.abs(y.iloc[test_ids] - estimate)))
            score = r2_score(y.iloc[test_ids], estimate) if "r2_score" in globals() else float(1 - np.sum((y.iloc[test_ids]-estimate)**2) / np.sum((y.iloc[test_ids]-y.iloc[test_ids].mean())**2))
            scores.append(score)
            print(label, "MAE:", round(mae, 2), "R2:", round(score, 4))
        print("Fitur sebelum/sesudah:", X_before.shape[1], X_after.shape[1])
        print("Perubahan R2:", round(scores[1] - scores[0], 4))
        self.status = "selesai"
        print("Status praktikum:", self.status)


if __name__ == "__main__":
    Praktikum().run()

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T04_feature_engineering",
    "berkas": "solusi_3.py",
    "seed_asal": 127,
    "jumlah_observasi_rancangan": 510,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
def laporan(judul):
    print("=" * 42)
    print(judul)
    print("=" * 42)


def eksperimen():
    laporan("Praktikum Machine Learning")
    rng = np.random.default_rng(211)
    rows = 390
    luas = rng.uniform(35, 220, rows)
    kamar = rng.integers(1, 6, rows)
    umur = rng.uniform(0, 35, rows)
    jarak = rng.uniform(0.5, 18, rows)
    noise = rng.normal(0, 12000, rows)
    harga = 2_400_000 * luas + 95_000_000 * kamar - 1_300_000 * umur - 4_500_000 * jarak + 180_000_000 + noise
    X = np.column_stack([luas, kamar, umur, jarak])
    y = harga
    order = rng.permutation(rows)
    edge = int(rows * .8)
    train_id, test_id = order[:edge], order[edge:]
    regressor = LinearRegression()
    regressor.fit(X[train_id], y[train_id])
    forecast = regressor.predict(X[test_id])
    mae = mean_absolute_error(y[test_id], forecast)
    rmse = np.sqrt(mean_squared_error(y[test_id], forecast))
    r2 = r2_score(y[test_id], forecast)
    new_house = np.array([[92, 3, 8, 4.5]])
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2:", round(r2, 4))
    print("Koefisien:", np.round(regressor.coef_, 2).tolist())
    print("Prediksi rumah baru:", round(regressor.predict(new_house)[0], 2))
    return True


berhasil = eksperimen()
if berhasil:
    print("Semua tahap utama telah dieksekusi.")
# Fitur luas, kamar, umur, dan jarak membentuk prediktor harga.
# Noise ditambahkan agar hubungan tidak terlalu sempurna.
# Pembagian data dilakukan dengan indeks acak.
# Model dilatih hanya menggunakan bagian pelatihan.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T07_regresi_linear_harga",
    "berkas": "solusi_4.py",
    "seed_asal": 211,
    "jumlah_observasi_rancangan": 390,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

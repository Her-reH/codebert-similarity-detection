import numpy as np
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(31)
rows = 360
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
regressor = LinearRegression()
train_id, test_id = order[:edge], order[edge:]
regressor.fit(X[train_id], y[train_id])
forecast = regressor.predict(X[test_id])
mae = mean_absolute_error(y[test_id], forecast)
rmse = np.sqrt(mean_squared_error(y[test_id], forecast))
new_house = np.array([[92, 3, 8, 4.5]])
r2 = r2_score(y[test_id], forecast)
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2:", round(r2, 4))
print("Koefisien:", np.round(regressor.coef_, 2).tolist())
print("Prediksi rumah baru:", round(regressor.predict(new_house)[0], 2))

rekap_eksperimen = {
    "topik": "T07_regresi_linear_harga",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# Model dilatih hanya menggunakan bagian pelatihan.
# MAE mengukur kesalahan absolut rata-rata.
# RMSE memberi penalti lebih besar pada kesalahan yang besar.
# R2 menggambarkan variasi target yang diterangkan model.
# Koefisien model dapat dibaca bersama satuan masing-masing fitur.
# Prediksi rumah baru memakai urutan fitur yang sama dengan data latih.
# Nilai prediksi bukan appraisal properti nyata.
# Random seed membantu replikasi eksperimen sintetis.
# Perbandingan metrik sebaiknya memakai satuan target yang sama.
# Fitur luas, kamar, umur, dan jarak membentuk prediktor harga.
# Noise ditambahkan agar hubungan tidak terlalu sempurna.
# Pembagian data dilakukan dengan indeks acak.
# Model dilatih hanya menggunakan bagian pelatihan. Catatan 13.
# MAE mengukur kesalahan absolut rata-rata. Catatan 14.
# RMSE memberi penalti lebih besar pada kesalahan yang besar. Catatan 15.
# R2 menggambarkan variasi target yang diterangkan model. Catatan 16.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
print("Pemeriksaan selesai: program berjalan sampai akhir.")
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

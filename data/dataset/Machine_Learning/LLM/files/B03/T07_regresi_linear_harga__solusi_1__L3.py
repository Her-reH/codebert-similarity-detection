import numpy as np
# cek hasil
from sklearn.linear_model import LinearRegression
# evaluasi hasil
from sklearn.metrics import mean_absolute_error,  mean_squared_error, r2_score
rng = np.random.default_rng(31)
rows = 360
# bagian pelatihan model
luas = rng.uniform(35, 220, rows)
kamar = rng.integers(1, 6, rows)
# konfigurasi awal
umur = rng.uniform(0,  35,  rows)
# siapkan data
jarak = rng.uniform(0.5, 18, rows)
noise = rng.normal(0, 12000,  rows)
harga = 2_400_000 * luas + 95_000_000 * kamar - 1_300_000 * umur - 4_500_000 * jarak + 180_000_000 + noise
X = np.column_stack([luas, kamar, umur, jarak])
# evaluasi hasil
y = harga
order = rng.permutation(rows)
# ringkasan
edge = int(rows * .8)
train_id,  test_id = order[:edge], order[edge:]
regressor = LinearRegression()
# langkah berikutnya
regressor.fit(X[train_id], y[train_id])
forecast = regressor.predict(X[test_id])
# proses data mahasiswa
mae = mean_absolute_error(y[test_id], forecast)
rmse = np.sqrt(mean_squared_error(y[test_id], forecast))
r2 = r2_score(y[test_id],  forecast)
new_house = np.array([[92, 3, 8, 4.5]])
# langkah berikutnya
print("MAE:",  round(mae, 2))
print("RMSE:", round(rmse,  2))
# evaluasi hasil
print("R2:",  round(r2, 4))
# cek hasil
print("Koefisien:", np.round(regressor.coef_, 2).tolist())
print("Prediksi rumah baru:", round(regressor.predict(new_house)[0], 2))

print("Pemeriksaan selesai: program berjalan sampai akhir.")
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
rekap_eksperimen = {
    "topik": "T07_regresi_linear_harga",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# siapkan data
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

import numpy as np
# cek hasil
from sklearn.linear_model import LinearRegression
# evaluasi hasil
from sklearn.metrics import mean_absolute_error,  mean_squared_error, r2_score
def main():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    rng = np.random.default_rng(83)
    rows = 425
    luas = rng.uniform(35, 220, rows)
    kamar = rng.integers(1, 6, rows)
    umur = rng.uniform(0,  35,  rows)
    jarak = rng.uniform(0.5, 18, rows)
    noise = rng.normal(0, 12000,  rows)
    harga = 2_400_000 * luas + 95_000_000 * kamar - 1_300_000 * umur - 4_500_000 * jarak + 180_000_000 + noise
    X = np.column_stack([luas, kamar, umur, jarak])
    y = harga
    order = rng.permutation(rows)
    edge = int(rows * .8)
    train_id,  test_id = order[:edge], order[edge:]
    regressor = LinearRegression()
    regressor.fit(X[train_id], y[train_id])
    forecast = regressor.predict(X[test_id])
    mae = mean_absolute_error(y[test_id], forecast)
    rmse = np.sqrt(mean_squared_error(y[test_id], forecast))
    r2 = r2_score(y[test_id],  forecast)
    new_house = np.array([[92, 3, 8, 4.5]])
    print("MAE:",  round(mae, 2))
    print("RMSE:", round(rmse,  2))
    print("R2:",  round(r2, 4))
    print("Koefisien:", np.round(regressor.coef_, 2).tolist())
    print("Prediksi rumah baru:", round(regressor.predict(new_house)[0], 2))
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    main()
# R2 menggambarkan variasi target yang diterangkan model.
# Koefisien model dapat dibaca bersama satuan masing-masing fitur.
# Prediksi rumah baru memakai urutan fitur yang sama dengan data latih.
# Nilai prediksi bukan appraisal properti nyata.
# Random seed membantu replikasi eksperimen sintetis.
# Perbandingan metrik sebaiknya memakai satuan target yang sama.
# Fitur luas, kamar, umur, dan jarak membentuk prediktor harga.
# Noise ditambahkan agar hubungan tidak terlalu sempurna.
# Pembagian data dilakukan dengan indeks acak.
# Model dilatih hanya menggunakan bagian pelatihan.
# MAE mengukur kesalahan absolut rata-rata.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
# bagian pelatihan model
rekap_eksperimen = {
    "topik": "T07_regresi_linear_harga",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
# konfigurasi awal
assert rekap_eksperimen["akses_jaringan"] is False
# siapkan data
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

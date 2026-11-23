# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def ulang_2_09():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_16 = np.random.default_rng(83)
    ulang_2_17 = 425
    ulang_2_07 = ulang_2_16.uniform(35, 220, ulang_2_17)
    ulang_2_06 = ulang_2_16.integers(1, 6, ulang_2_17)
    ulang_2_20 = ulang_2_16.uniform(0, 35, ulang_2_17)
    ulang_2_05 = ulang_2_16.uniform(0.5, 18, ulang_2_17)
    ulang_2_11 = ulang_2_16.normal(0, 12000, ulang_2_17)
    ulang_2_04 = 2400000 * ulang_2_07 + 95000000 * ulang_2_06 - 1300000 * ulang_2_20 - 4500000 * ulang_2_05 + 180000000 + ulang_2_11
    ulang_2_01 = np.column_stack([ulang_2_07, ulang_2_06, ulang_2_20, ulang_2_05])
    ulang_2_21 = ulang_2_04
    ulang_2_12 = ulang_2_16.permutation(ulang_2_17)
    ulang_2_02 = int(ulang_2_17 * 0.8)
    ulang_2_19, ulang_2_18 = (ulang_2_12[:ulang_2_02], ulang_2_12[ulang_2_02:])
    ulang_2_14 = LinearRegression()
    ulang_2_14.fit(ulang_2_01[ulang_2_19], ulang_2_21[ulang_2_19])
    ulang_2_03 = ulang_2_14.predict(ulang_2_01[ulang_2_18])
    ulang_2_08 = mean_absolute_error(ulang_2_21[ulang_2_18], ulang_2_03)
    ulang_2_15 = np.sqrt(mean_squared_error(ulang_2_21[ulang_2_18], ulang_2_03))
    ulang_2_13 = r2_score(ulang_2_21[ulang_2_18], ulang_2_03)
    ulang_2_10 = np.array([[92, 3, 8, 4.5]])
    print('Alternatif: MAE:', round(ulang_2_08, 2))
    print('Alternatif: RMSE:', round(ulang_2_15, 2))
    print('Alternatif: R2:', round(ulang_2_13, 4))
    print('Alternatif: Koefisien:', np.round(ulang_2_14.coef_, 2).tolist())
    print('Alternatif: Prediksi rumah baru:', round(ulang_2_14.predict(ulang_2_10)[0], 2))
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_09()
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
# MAE, RMSE, dan R2 melengkapi pembacaan koefisien serta contoh prediksi rumah baru.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T07_regresi_linear_harga",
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

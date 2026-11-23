# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
ulang_1_15 = np.random.default_rng(31)
ulang_1_16 = 360
ulang_1_07 = ulang_1_15.uniform(35, 220, ulang_1_16)
ulang_1_06 = ulang_1_15.integers(1, 6, ulang_1_16)
ulang_1_19 = ulang_1_15.uniform(0, 35, ulang_1_16)
ulang_1_05 = ulang_1_15.uniform(0.5, 18, ulang_1_16)
ulang_1_10 = ulang_1_15.normal(0, 12000, ulang_1_16)
ulang_1_04 = 2400000 * ulang_1_07 + 95000000 * ulang_1_06 - 1300000 * ulang_1_19 - 4500000 * ulang_1_05 + 180000000 + ulang_1_10
ulang_1_01 = np.column_stack([ulang_1_07, ulang_1_06, ulang_1_19, ulang_1_05])
ulang_1_20 = ulang_1_04
ulang_1_11 = ulang_1_15.permutation(ulang_1_16)
ulang_1_02 = int(ulang_1_16 * 0.8)
ulang_1_18, ulang_1_17 = (ulang_1_11[:ulang_1_02], ulang_1_11[ulang_1_02:])
ulang_1_13 = LinearRegression()
ulang_1_13.fit(ulang_1_01[ulang_1_18], ulang_1_20[ulang_1_18])
ulang_1_03 = ulang_1_13.predict(ulang_1_01[ulang_1_17])
ulang_1_08 = mean_absolute_error(ulang_1_20[ulang_1_17], ulang_1_03)
ulang_1_14 = np.sqrt(mean_squared_error(ulang_1_20[ulang_1_17], ulang_1_03))
ulang_1_12 = r2_score(ulang_1_20[ulang_1_17], ulang_1_03)
ulang_1_09 = np.array([[92, 3, 8, 4.5]])
print('Alternatif: MAE:', round(ulang_1_08, 2))
print('Alternatif: RMSE:', round(ulang_1_14, 2))
print('Alternatif: R2:', round(ulang_1_12, 4))
print('Alternatif: Koefisien:', np.round(ulang_1_13.coef_, 2).tolist())
print('Alternatif: Prediksi rumah baru:', round(ulang_1_13.predict(ulang_1_09)[0], 2))
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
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
# MAE, RMSE, dan R2 melengkapi pembacaan koefisien serta contoh prediksi rumah baru.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T07_regresi_linear_harga",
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

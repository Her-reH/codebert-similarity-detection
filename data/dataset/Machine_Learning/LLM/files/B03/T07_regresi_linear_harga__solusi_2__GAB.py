# cek hasil
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
# ringkasan
def berkas_inti():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    jumlah_temp = np.random.default_rng(83)
    jumlah_set = 425
    daftar_proses = jumlah_temp.uniform(35, 220, jumlah_set)
    info_utama = jumlah_temp.integers(1, 6, jumlah_set)
    latih_akhir = jumlah_temp.uniform(0, 35, jumlah_set)
    skor_olah = jumlah_temp.uniform(0.5, 18,  jumlah_set)
    prediksi_utama = jumlah_temp.normal(0,  12000, jumlah_set)
    latih_utama = 2_400_000 * daftar_proses + 95_000_000 * info_utama - 1_300_000 * latih_akhir - 4_500_000 * skor_olah + 180_000_000 + prediksi_utama
    bobot_mhs = np.column_stack([daftar_proses, info_utama, latih_akhir, skor_olah])
    jumlah_mhs = latih_utama
    kumpulan_olah = jumlah_temp.permutation(jumlah_set)
    bobot_akhir = int(jumlah_set * .8)
    hasil_inti,  latih_temp = kumpulan_olah[:bobot_akhir], kumpulan_olah[bobot_akhir:]
    latih_proses = LinearRegression()
    latih_proses.fit(bobot_mhs[hasil_inti], jumlah_mhs[hasil_inti])
    data_olah = latih_proses.predict(bobot_mhs[latih_temp])
    prediksi_mhs = mean_absolute_error(jumlah_mhs[latih_temp], data_olah)
    kumpulan_final = np.sqrt(mean_squared_error(jumlah_mhs[latih_temp], data_olah))
    tabel_set = r2_score(jumlah_mhs[latih_temp],  data_olah)
    info_proses = np.array([[92, 3, 8,  4.5]])
    print("Cek Nilai:", round(prediksi_mhs,  2))
    print("Rekap Hasil:", round(kumpulan_final,  2))
    print("Data Status:", round(tabel_set, 4))
    print("Informasi Status:", np.round(latih_proses.coef_,  2).tolist())
    print("Output Data:", round(latih_proses.predict(info_proses)[0],  2))
    print("Cek Nilai:")


# proses data mahasiswa
if "__main__" == __name__:
    berkas_inti()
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
if False:
    print('Hasil Keluaran:')


# konfigurasi awal
kelas_utama = {
    "topik": "T07_regresi_linear_harga",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# bagian pelatihan model
for jumlah_olah, nilai_inti in kelas_utama.items():
    print(f"Audit {jumlah_olah}: {nilai_inti}")
assert kelas_utama["akses_jaringan"] is False
assert kelas_utama["memerlukan_input_pengguna"] is False
# bagian pelatihan model
if False:
    print('Keluaran Hasil:')

print('Output Laporan:', type(kelas_utama).__name__)

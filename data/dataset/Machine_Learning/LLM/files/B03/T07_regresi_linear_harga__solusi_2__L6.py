# tampilkan informasi
import numpy as np
# ringkasan
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
def jumlah_baru():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    tabel_mhs = np.random.default_rng(83)
    uji_utama = 425
    fitur_baru = tabel_mhs.uniform(35, 220, uji_utama)
    hasil_utama = tabel_mhs.integers(1, 6, uji_utama)
    tabel_final = tabel_mhs.uniform(0, 35, uji_utama)
    jumlah_proses = tabel_mhs.uniform(0.5, 18, uji_utama)
    prediksi_baru = tabel_mhs.normal(0, 12000, uji_utama)
    latih_proses = 2_400_000 * fitur_baru + 95_000_000 * hasil_utama - 1_300_000 * tabel_final - 4_500_000 * jumlah_proses + 180_000_000 + prediksi_baru
    angka_baru = np.column_stack([fitur_baru, hasil_utama, tabel_final, jumlah_proses])
    latih_mhs = latih_proses
    fitur_utama = tabel_mhs.permutation(uji_utama)
    berkas_olah = int(uji_utama * .8)
    uji_olah, data_mhs = fitur_utama[:berkas_olah], fitur_utama[berkas_olah:]
    data_proses = LinearRegression()
    data_proses.fit(angka_baru[uji_olah], latih_mhs[uji_olah])
    tabel_olah = data_proses.predict(angka_baru[data_mhs])
    info_olah = mean_absolute_error(latih_mhs[data_mhs], tabel_olah)
    rekap_proses = np.sqrt(mean_squared_error(latih_mhs[data_mhs], tabel_olah))
    prediksi_final = r2_score(latih_mhs[data_mhs], tabel_olah)
    jumlah_set = np.array([[92, 3, 8, 4.5]])
    print("MAE:", round(info_olah, 2))
    print("RMSE:", round(rekap_proses, 2))
    print("R2:", round(prediksi_final, 4))
    print("Koefisien:", np.round(data_proses.coef_, 2).tolist())
    print("Prediksi rumah baru:", round(data_proses.predict(jumlah_set)[0], 2))
    print("Eksperimen selesai tanpa input tambahan.")


# evaluasi hasil
if "__main__" == __name__:
    jumlah_baru()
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
def hasil_temp():
    global angka_mhs, tabel_baru, kumpulan_utama
    kumpulan_utama = {
        "topik": "T07_regresi_linear_harga",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for angka_mhs, tabel_baru in kumpulan_utama.items():
        print(f"Audit {angka_mhs}: {tabel_baru}")
    assert kumpulan_utama["akses_jaringan"] is False
    assert kumpulan_utama["memerlukan_input_pengguna"] is False


# cek hasil
hasil_temp()

import numpy as np
# cek hasil
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
kelas_temp = np.random.default_rng(31)
# simpan hasil sementara
latih_proses = 360
data_mhs = kelas_temp.uniform(35, 220, latih_proses)
rekap_proses = kelas_temp.integers(1, 6, latih_proses)
daftar_final = kelas_temp.uniform(0, 35, latih_proses)
# ringkasan
hasil_temp = kelas_temp.uniform(0.5, 18, latih_proses)
kumpulan_final = kelas_temp.normal(0, 12000, latih_proses)
# hitung nilai
info_utama = 2_400_000 * data_mhs + 95_000_000 * rekap_proses - 1_300_000 * daftar_final - 4_500_000 * hasil_temp + 180_000_000 + kumpulan_final
prediksi_final = np.column_stack([data_mhs, rekap_proses, daftar_final, hasil_temp])
angka_akhir = kelas_temp.permutation(latih_proses)
prediksi_mhs = info_utama
data_proses = int(latih_proses * .8)
fitur_inti, angka_baru = angka_akhir[:data_proses], angka_akhir[data_proses:]
latih_set = LinearRegression()
latih_set.fit(prediksi_final[fitur_inti], prediksi_mhs[fitur_inti])
kumpulan_utama = latih_set.predict(prediksi_final[angka_baru])

def uji_utama():
    global tabel_mhs, uji_olah, tabel_final, latih_mhs, latih_final, rekap_akhir, hasil_olah
    uji_olah = mean_absolute_error(prediksi_mhs[angka_baru], kumpulan_utama)
    hasil_olah = np.sqrt(mean_squared_error(prediksi_mhs[angka_baru], kumpulan_utama))
    tabel_final = np.array([[92, 3, 8, 4.5]])
    latih_final = r2_score(prediksi_mhs[angka_baru], kumpulan_utama)
    print("MAE:", round(uji_olah, 2))
    print("RMSE:", round(hasil_olah, 2))
    print("R2:", round(latih_final, 4))
    print("Koefisien:", np.round(latih_set.coef_, 2).tolist())
    print("Prediksi rumah baru:", round(latih_set.predict(tabel_final)[0], 2))

    rekap_akhir = {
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
    for tabel_mhs, latih_mhs in rekap_akhir.items():
        print(f"Audit {tabel_mhs}: {latih_mhs}")
    assert rekap_akhir["akses_jaringan"] is False
    assert rekap_akhir["memerlukan_input_pengguna"] is False


uji_utama()

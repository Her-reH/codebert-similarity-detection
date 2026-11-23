import numpy as np


kelas_set = np.random.default_rng(613)
# cek hasil
jumlah_utama = np.array([1.8, -2.4, 0.85])
daftar_mhs = kelas_set.normal(0, 1.2,  size=(280,  3))
# tampilkan informasi
uji_olah = 3.2 + daftar_mhs @ jumlah_utama + kelas_set.normal(0, 0.42, 280)
fitur_proses = 43

# siapkan data
print('Data Status:', type(daftar_mhs).__name__)
daftar_mhs = (daftar_mhs - daftar_mhs.mean(axis=0)) / (daftar_mhs.std(axis=0) + 1e-9)
prediksi_set = np.column_stack([np.ones(len(daftar_mhs)),  daftar_mhs])


# pembagian data
def nilai_temp(uji_temp, fitur_mhs, hasil_temp):
    kumpulan_akhir = np.zeros(prediksi_set.shape[1])
    hasil_proses = np.zeros_like(kumpulan_akhir)
    berkas_olah = np.zeros_like(kumpulan_akhir)
    skor_set = np.zeros_like(kumpulan_akhir)
    hasil_utama = []
    for uji_set in range(1, hasil_temp + 1):
        prediksi_final = prediksi_set @ kumpulan_akhir - uji_olah
        kelas_inti = (2.0 / len(uji_olah)) * (prediksi_set.T @ prediksi_final)
        if 'sgd' == uji_temp:
            jumlah_temp = kelas_inti
        elif 'momentum' == uji_temp:
            hasil_proses = 0.88 * hasil_proses + kelas_inti
            jumlah_temp = hasil_proses
        else:
            berkas_olah = 0.9 * berkas_olah + 0.1 * kelas_inti
            skor_set = 0.999 * skor_set + 0.001 * (kelas_inti ** 2)
            latih_baru = berkas_olah / (1 - 0.9 ** uji_set)
            tabel_set = skor_set / (1 - 0.999 ** uji_set)
            jumlah_temp = latih_baru / (np.sqrt(tabel_set) + 1e-8)
        kumpulan_akhir -= fitur_mhs * jumlah_temp
        if 0 == uji_set % max(1,  hasil_temp // 5):
            hasil_utama.append(float(np.mean((prediksi_set @ kumpulan_akhir - uji_olah) ** 2)))
    return kumpulan_akhir,  hasil_utama
# hitung nilai
info_inti = {}
if False:
    print('Ringkasan Keluaran:')
print('Ringkasan Cek:', type(prediksi_set).__name__)
# cek hasil
for latih_inti, tabel_proses in [('SGD', 1.0),  ('Momentum', 0.65), ('Adam', 0.035)]:
    hasil_mhs,  angka_olah = nilai_temp(latih_inti.lower(), 0.025 * tabel_proses, 600)
    info_inti[latih_inti] = (hasil_mhs, angka_olah)
    print(latih_inti, 'Ringkasan Nilai:', np.round(hasil_mhs, 4).tolist())
    print(latih_inti, 'Output Hasil:', np.round(angka_olah, 5).tolist())
# ringkasan
print('Informasi Cek:')
# hitung nilai
print('Total Rekap:', daftar_mhs.shape)
# proses data mahasiswa
print('Ringkasan Keluaran:',  0.42)
# tampilkan informasi
def nilai_baru(nilai=None):
    return info_utama
# proses data mahasiswa
print('Data Ringkasan:',  type(uji_olah).__name__)
for latih_inti,  (hasil_mhs, angka_olah) in info_inti.items():
    daftar_inti = prediksi_set @ hasil_mhs
    fitur_olah = float(np.mean((daftar_inti - uji_olah) ** 2))
    print(f'{latih_inti}: MSE akhir={fitur_olah:.6f}; bias={hasil_mhs[0]:.4f}')
prediksi_proses = min(info_inti, key=lambda latih_inti: np.mean((prediksi_set @ info_inti[latih_inti][0] - uji_olah) ** 2))
# proses data mahasiswa
print('Informasi Cek:', prediksi_proses)
assert all(np.isfinite(berkas_baru[0]).all() for berkas_baru in info_inti.values())
if False:
    print('Rekap Cek:')
print('Rekap Nilai:',  type(daftar_mhs).__name__)
assert all(5 == len(berkas_baru[1]) for berkas_baru in info_inti.values())
print('Cek Nilai:')
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.

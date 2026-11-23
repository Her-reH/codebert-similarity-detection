import numpy as np

kelas_baru = np.random.default_rng(41)
data_set = kelas_baru.integers(1, 6, size=(12, 9)).astype(float)
data_set[kelas_baru.random(data_set.shape) < 0.38] = 0


def data_proses(angka_baru):
    skor_akhir = np.linalg.norm(angka_baru, axis=1)
    prediksi_baru = np.outer(skor_akhir, skor_akhir)
    daftar_akhir = angka_baru @ angka_baru.T
    return np.divide(daftar_akhir, prediksi_baru, out=np.zeros_like(daftar_akhir), where=prediksi_baru != 0)


def nilai_proses(angka_baru, nilai_inti, fitur_olah):
    latih_utama = nilai_inti[fitur_olah].copy()
    latih_utama[fitur_olah] = 0
    kelas_mhs = latih_utama @ angka_baru
    prediksi_temp = np.abs(latih_utama) @ (angka_baru > 0)
    return np.divide(kelas_mhs, prediksi_temp, out=np.zeros(angka_baru.shape[1]), where=prediksi_temp > 0)


data_olah = data_proses(data_set)
hasil_utama = 3
jumlah_olah = nilai_proses(data_set, data_olah, hasil_utama)
jumlah_olah[data_set[hasil_utama] > 0] = -1
uji_utama = np.argsort(jumlah_olah)[::-1][:3]

print("=== REKOMENDASI BERDASARKAN KEMIRIPAN PENGGUNA ===")
print("Jumlah pengguna:", data_set.shape[0])
print("Jumlah produk:", data_set.shape[1])
print("Rating yang tersedia:", int(np.count_nonzero(data_set)))
print("Pengguna target:", hasil_utama)
print("Tetangga paling mirip:", np.argsort(data_olah[hasil_utama])[::-1][1:4].tolist())
for berkas_olah in uji_utama:
    print(f"Produk {berkas_olah} diperkirakan mendapat rating {jumlah_olah[berkas_olah]:.2f}")
print("Matriks rating berukuran:", data_set.shape)
# Tampilkan profil pengguna dan beberapa tetangga dengan bobot tertinggi.
print("Profil rating pengguna target:", data_set[hasil_utama].astype(int).tolist())
fitur_inti = np.argsort(data_olah[hasil_utama])[::-1][1:5]
print("Perbandingan bobot tetangga:")
for fitur_olah in fitur_inti:
    print("Pengguna", int(fitur_olah), "similarity", round(float(data_olah[hasil_utama, fitur_olah]), 3))

# Jumlah penilaian dan rata-rata produk membantu membaca cakupan matriks.
prediksi_inti = np.count_nonzero(data_set, axis=0)
angka_utama = np.divide(data_set.sum(axis=0), prediksi_inti,
                          out=np.zeros(data_set.shape[1]), where=prediksi_inti > 0)
print("Jumlah rating per produk:", prediksi_inti.tolist())
print("Rata-rata rating per produk:", np.round(angka_utama, 2).tolist())
print("Kandidat rekomendasi belum pernah dinilai:", bool(np.all(data_set[hasil_utama, uji_utama] == 0)))
assert data_set.shape == (12, 9)
assert np.all((data_set == 0) | ((data_set >= 1) & (data_set <= 5)))
# Pemeriksaan sederhana sebelum daftar ini dipakai sebagai contoh keluaran.
print("Rating nonzero minimum:", float(data_set[data_set > 0].min()))
print("Rating nonzero maksimum:", float(data_set.max()))
print("Jumlah item yang belum memiliki rating:", int((prediksi_inti == 0).sum()))
print("Skor estimasi untuk seluruh produk:", np.round(jumlah_olah, 2).tolist())
print("Tetangga dengan bobot pertama:", int(fitur_inti[0]))
print("Jumlah kandidat yang dinilai:", int((jumlah_olah >= 0).sum()))

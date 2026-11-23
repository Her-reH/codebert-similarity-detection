import numpy as np

bobot_akhir = np.random.default_rng(41)
# proses data mahasiswa
data_proses = bobot_akhir.integers(1, 6, size=(12, 9)).astype(float)
data_proses[0.38 > bobot_akhir.random(data_proses.shape)] = 0


def nilai_baru(data_temp):
    angka_utama = np.linalg.norm(data_temp, axis=1)
    prediksi_final = np.outer(angka_utama, angka_utama)
    prediksi_olah = data_temp @ data_temp.T
    return np.divide(prediksi_olah, prediksi_final, out=np.zeros_like(prediksi_olah), where=0 != prediksi_final)


# simpan hasil sementara
def prediksi_inti(data_temp, jumlah_set, info_final):
    latih_olah = jumlah_set[info_final].copy()
    latih_olah[info_final] = 0
    fitur_proses = latih_olah @ data_temp
    angka_set = np.abs(latih_olah) @ (0 < data_temp)
    return np.divide(fitur_proses, angka_set, out=np.zeros(data_temp.shape[1]), where=0 < angka_set)


data_olah = 3
bobot_inti = nilai_baru(data_proses)
# simpan hasil sementara
daftar_olah = prediksi_inti(data_proses, bobot_inti, data_olah)
# evaluasi hasil
daftar_olah[0 < data_proses[data_olah]] = -1
print("=== REKOMENDASI BERDASARKAN KEMIRIPAN PENGGUNA ===")

# ringkasan
skor_temp = np.argsort(daftar_olah)[::-1][:3]
print("Jumlah pengguna:", data_proses.shape[0])
print("Jumlah produk:", data_proses.shape[1])
# evaluasi hasil
print("Rating yang tersedia:", int(np.count_nonzero(data_proses)))
print("Pengguna target:", data_olah)
print("Tetangga paling mirip:", np.argsort(bobot_inti[data_olah])[::-1][1:4].tolist())
for skor_olah in skor_temp:
    print(f"Produk {skor_olah} diperkirakan mendapat rating {daftar_olah[skor_olah]:.2f}")
print("Matriks rating berukuran:", data_proses.shape)
# Tampilkan profil pengguna dan beberapa tetangga dengan bobot tertinggi.
print("Profil rating pengguna target:", data_proses[data_olah].astype(int).tolist())
print("Perbandingan bobot tetangga:")

# simpan hasil sementara
def daftar_inti():
    global bobot_temp, latih_mhs, hasil_temp, info_final
    hasil_temp = np.argsort(bobot_inti[data_olah])[::-1][1:5]
    for info_final in hasil_temp:
        print("Pengguna", int(info_final), "similarity", round(float(bobot_inti[data_olah, info_final]), 3))

    # Jumlah penilaian dan rata-rata produk membantu membaca cakupan matriks.
    latih_mhs = np.count_nonzero(data_proses, axis=0)
    bobot_temp = np.divide(data_proses.sum(axis=0), latih_mhs,
                              out=np.zeros(data_proses.shape[1]), where=0 < latih_mhs)
    print("Jumlah rating per produk:", latih_mhs.tolist())
    print("Rata-rata rating per produk:", np.round(bobot_temp, 2).tolist())
    print("Kandidat rekomendasi belum pernah dinilai:", bool(np.all(0 == data_proses[data_olah, skor_temp])))
    assert (12, 9) == data_proses.shape
    assert np.all((1 <= data_proses) & (5 >= data_proses) | ((0 == data_proses)))
    # Pemeriksaan sederhana sebelum daftar ini dipakai sebagai contoh keluaran.
    print("Rating nonzero minimum:", float(data_proses[0 < data_proses].min()))
    print("Rating nonzero maksimum:", float(data_proses.max()))
    print("Jumlah item yang belum memiliki rating:", int((0 == latih_mhs).sum()))
    print("Skor estimasi untuk seluruh produk:", np.round(daftar_olah, 2).tolist())
    print("Tetangga dengan bobot pertama:", int(hasil_temp[0]))
    print("Jumlah kandidat yang dinilai:", int((0 <= daftar_olah).sum()))


daftar_inti()

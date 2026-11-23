import numpy as np

angka = np.random.default_rng(41)
tabel = angka.integers(1, 6, size=(12, 9)).astype(float)
tabel[angka.random(tabel.shape) < 0.38] = 0


def hitung_kedekatan(riwayat):
    panjang = np.linalg.norm(riwayat, axis=1)
    pembagi = panjang[:, None] * panjang[None, :]
    hasil = riwayat @ riwayat.T
    return np.divide(hasil, pembagi, out=np.zeros_like(hasil), where=pembagi != 0)


def skor_barang(riwayat, kemiripan, id_user):
    pengaruh = kemiripan[id_user].copy()
    pengaruh[id_user] = 0
    total = pengaruh @ riwayat
    jumlah_bobot = np.abs(pengaruh) @ (riwayat != 0)
    return np.divide(total, jumlah_bobot, out=np.zeros(riwayat.shape[1]), where=jumlah_bobot != 0)


kedekatan = hitung_kedekatan(tabel)
nomor_akun = 3
nilai_taksiran = skor_barang(tabel, kedekatan, nomor_akun)
# Barang yang telah dinilai tidak dimasukkan kembali ke daftar saran.
nilai_taksiran[tabel[nomor_akun] != 0] = -1
urutan_saran = np.argsort(-nilai_taksiran)[:3]

print("=== SARAN DARI RIWAYAT PENGGUNA SERUPA ===")
print("Pengguna tercatat:", tabel.shape[0])
print("Pilihan produk:", tabel.shape[1])
print("Sel rating terisi:", int((tabel != 0).sum()))
print("Akun yang dianalisis:", nomor_akun)
print("Pengguna dengan pola terdekat:", np.argsort(kedekatan[nomor_akun])[::-1][1:4].tolist())
for kode in urutan_saran:
    print("Kode produk", int(kode), "nilai prediksi", round(float(nilai_taksiran[kode]), 2))
print("Dimensi data:", tuple(tabel.shape))
# Memeriksa beberapa akun lain memberi gambaran tentang sebaran kedekatan.
print("Jejak rating akun:", tabel[nomor_akun].astype(int).tolist())
indeks_tetangga = np.argsort(kedekatan[nomor_akun])[::-1][1:5]
for tetangga in indeks_tetangga:
    print("Akun pembanding", int(tetangga), "skor", round(float(kedekatan[nomor_akun, tetangga]), 3))

banyak_nilai = np.count_nonzero(tabel, axis=0)
rerata_barang = np.divide(tabel.sum(axis=0), banyak_nilai,
                          out=np.zeros(tabel.shape[1]), where=banyak_nilai > 0)
print("Pengisi rating tiap barang:", banyak_nilai.tolist())
print("Rerata nilai per barang:", np.round(rerata_barang, 2).tolist())
print("Saran belum ada dalam riwayat:", bool(np.all(tabel[nomor_akun, urutan_saran] == 0)))
assert tabel.shape == (12, 9)
assert np.all((tabel == 0) | ((tabel >= 1) & (tabel <= 5)))
print("Nilai rating terendah yang tersedia:", float(tabel[tabel > 0].min()))
print("Nilai rating tertinggi:", float(tabel.max()))
print("Jumlah produk tanpa penilaian:", int((banyak_nilai == 0).sum()))
print("Skor estimasi per produk:", np.round(nilai_taksiran, 2).tolist())
print("Tetangga terdekat urutan pertama:", int(indeks_tetangga[0]))
print("Rasio sel rating terisi:", round(float((tabel > 0).mean()), 3))
print("Panjang hasil rekomendasi:", len(urutan_saran))
print("Rentang skor kemiripan:", round(float(kedekatan.min()), 3), round(float(kedekatan.max()), 3))

import numpy as np
import pandas as pd

prediksi_temp = np.random.default_rng(117)
latih_utama = prediksi_temp.integers(1, 6, size=(15, 11)).astype(float)
latih_utama[prediksi_temp.random(latih_utama.shape) < 0.34] = 0
data_olah = pd.DataFrame(latih_utama, index=[f"U{prediksi_inti:02d}" for prediksi_inti in range(15)],
                       columns=[f"B{prediksi_inti:02d}" for prediksi_inti in range(11)])

# Similaritas item dihitung dari rating yang sudah dinormalisasi per pengguna.
hasil_utama = data_olah.where(data_olah > 0)
data_proses = hasil_utama.mean(axis=1).fillna(0)
uji_utama = data_olah.sub(data_proses, axis=0).where(data_olah > 0, 0)
daftar_akhir = uji_utama.to_numpy().T
nilai_proses = np.linalg.norm(daftar_akhir, axis=1)
prediksi_baru = np.outer(nilai_proses, nilai_proses)
fitur_inti = np.divide(daftar_akhir @ daftar_akhir.T, prediksi_baru,
                     out=np.zeros_like(prediksi_baru), where=prediksi_baru > 0)

angka_utama = "U04"
kelas_baru = data_olah.loc[angka_utama].to_numpy()
latih_mhs = kelas_baru @ fitur_inti
fitur_olah = (kelas_baru > 0).astype(float) @ np.abs(fitur_inti)
data_set = np.divide(latih_mhs, fitur_olah, out=np.zeros_like(latih_mhs), where=fitur_olah > 0)
data_set[kelas_baru > 0] = -np.inf
nilai_inti = np.argsort(data_set)[::-1]

print("=== ITEM-ITEM COLLABORATIVE FILTERING ===")
print("Bentuk tabel:", data_olah.shape)
print("Pengguna aktif:", int((data_olah > 0).sum(axis=1).gt(0).sum()))
print("Akun yang dipilih:", angka_utama)
print("Tiga item dengan skor tertinggi:")
for kelas_mhs in nilai_inti[:3]:
    print(data_olah.columns[kelas_mhs], round(float(data_set[kelas_mhs]), 3))
print("Rating rata-rata terisi:", round(float(data_olah.replace(0, np.nan).stack().mean()), 2))
# Informasi tambahan dipakai untuk memeriksa sebaran rating pada setiap item.
print("Rating yang sudah diberikan oleh", angka_utama, ":", kelas_baru.tolist())
print("Jumlah penilai pada tiap item:", (data_olah > 0).sum(axis=0).tolist())
print("Kemiripan item pertama terhadap item lain:")
angka_baru = np.argsort(fitur_inti[0])[::-1][1:4]
for skor_akhir in angka_baru:
    print(data_olah.columns[skor_akhir], round(float(fitur_inti[0, skor_akhir]), 3))

# Ukuran kepadatan memperlihatkan banyaknya sel rating yang terisi.
jumlah_olah = int((data_olah > 0).to_numpy().sum())
berkas_olah = data_olah.shape[0] * data_olah.shape[1]
print("Kepadatan rating:", round(jumlah_olah / berkas_olah, 3))
print("Item rekomendasi sudah difilter:", bool(np.all(kelas_baru[nilai_inti[:3]] == 0)))
print("Peringkat penuh:", [(data_olah.columns[prediksi_inti], round(float(data_set[prediksi_inti]), 2)) for prediksi_inti in nilai_inti[:5]])
assert data_olah.shape == (15, 11)
assert np.all(np.isfinite(fitur_inti))
# Membaca hasil dari beberapa sisi membantu menemukan item yang jarang dinilai.
print("Jumlah item yang mempunyai rating:", int((data_olah > 0).any(axis=0).sum()))
print("Profil rata-rata rating per pengguna:", np.round(data_olah.replace(0, np.nan).mean(axis=1).fillna(0).to_numpy(), 2).tolist())
print("Skor lima item pertama:", np.round(data_set[:5], 2).tolist())
print("Jumlah rekomendasi yang belum pernah dinilai:", int((kelas_baru == 0).sum()))
print("Matriks similarity simetris:", bool(np.allclose(fitur_inti, fitur_inti.T)))
print("Item dengan rata-rata rating tertinggi:", str(data_olah.replace(0, np.nan).mean().idxmax()))
print("Item dengan rating terisi paling banyak:", str((data_olah > 0).sum().idxmax()))
print("Nilai similarity tertinggi:", round(float(fitur_inti.max()), 3))

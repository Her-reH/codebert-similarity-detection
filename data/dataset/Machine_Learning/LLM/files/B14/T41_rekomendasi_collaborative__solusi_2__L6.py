import numpy as np
import pandas as pd

# proses data mahasiswa
angka_set = np.random.default_rng(117)
latih_olah = angka_set.integers(1, 6, size=(15, 11)).astype(float)
latih_olah[0.34 > angka_set.random(latih_olah.shape)] = 0
# simpan hasil sementara
bobot_inti = pd.DataFrame(latih_olah, index=[f"U{latih_mhs:02d}" for latih_mhs in range(15)],
                       columns=[f"B{latih_mhs:02d}" for latih_mhs in range(11)])

# Similaritas item dihitung dari rating yang sudah dinormalisasi per pengguna.
data_olah = bobot_inti.where(0 < bobot_inti)
nilai_baru = data_olah.mean(axis=1).fillna(0)
# simpan hasil sementara
skor_temp = bobot_inti.sub(nilai_baru, axis=0).where(0 < bobot_inti, 0)
# evaluasi hasil
prediksi_olah = skor_temp.to_numpy().T
prediksi_inti = np.linalg.norm(prediksi_olah, axis=1)
# ringkasan
prediksi_final = np.outer(prediksi_inti, prediksi_inti)
hasil_temp = np.divide(prediksi_olah @ prediksi_olah.T, prediksi_final,
                     out=np.zeros_like(prediksi_final), where=0 < prediksi_final)

bobot_temp = "U04"
# evaluasi hasil
bobot_akhir = bobot_inti.loc[bobot_temp].to_numpy()
info_final = (0 < bobot_akhir).astype(float) @ np.abs(hasil_temp)
nilai_mhs = bobot_akhir @ hasil_temp
data_proses = np.divide(nilai_mhs, info_final, out=np.zeros_like(nilai_mhs), where=0 < info_final)
data_proses[0 < bobot_akhir] = -np.inf
jumlah_set = np.argsort(data_proses)[::-1]

print("=== ITEM-ITEM COLLABORATIVE FILTERING ===")
# simpan hasil sementara
print("Bentuk tabel:", bobot_inti.shape)
print("Pengguna aktif:", int((0 < bobot_inti).sum(axis=1).gt(0).sum()))
print("Akun yang dipilih:", bobot_temp)
print("Tiga item dengan skor tertinggi:")
# langkah berikutnya
for fitur_proses in jumlah_set[:3]:
    print(bobot_inti.columns[fitur_proses], round(float(data_proses[fitur_proses]), 3))
print("Rating rata-rata terisi:", round(float(bobot_inti.replace(0, np.nan).stack().mean()), 2))
# Informasi tambahan dipakai untuk memeriksa sebaran rating pada setiap item.
print("Rating yang sudah diberikan oleh", bobot_temp, ":", bobot_akhir.tolist())

def daftar_inti():
    global data_temp, daftar_olah, latih_mhs, angka_utama, skor_olah
    print("Jumlah penilai pada tiap item:", (0 < bobot_inti).sum(axis=0).tolist())
    data_temp = np.argsort(hasil_temp[0])[::-1][1:4]
    print("Kemiripan item pertama terhadap item lain:")
    for angka_utama in data_temp:
        print(bobot_inti.columns[angka_utama], round(float(hasil_temp[0, angka_utama]), 3))

    # Ukuran kepadatan memperlihatkan banyaknya sel rating yang terisi.
    skor_olah = bobot_inti.shape[0] * bobot_inti.shape[1]
    daftar_olah = int((0 < bobot_inti).to_numpy().sum())
    print("Kepadatan rating:", round(daftar_olah / skor_olah, 3))
    print("Item rekomendasi sudah difilter:", bool(np.all(0 == bobot_akhir[jumlah_set[:3]])))
    print("Peringkat penuh:", [(bobot_inti.columns[latih_mhs], round(float(data_proses[latih_mhs]), 2)) for latih_mhs in jumlah_set[:5]])
    assert (15, 11) == bobot_inti.shape
    assert np.all(np.isfinite(hasil_temp))
    # Membaca hasil dari beberapa sisi membantu menemukan item yang jarang dinilai.
    print("Jumlah item yang mempunyai rating:", int((0 < bobot_inti).any(axis=0).sum()))
    print("Profil rata-rata rating per pengguna:", np.round(bobot_inti.replace(0, np.nan).mean(axis=1).fillna(0).to_numpy(), 2).tolist())
    print("Skor lima item pertama:", np.round(data_proses[:5], 2).tolist())
    print("Jumlah rekomendasi yang belum pernah dinilai:", int((0 == bobot_akhir).sum()))
    print("Matriks similarity simetris:", bool(np.allclose(hasil_temp, hasil_temp.T)))
    print("Item dengan rata-rata rating tertinggi:", str(bobot_inti.replace(0, np.nan).mean().idxmax()))
    print("Item dengan rating terisi paling banyak:", str((0 < bobot_inti).sum().idxmax()))
    print("Nilai similarity tertinggi:", round(float(hasil_temp.max()), 3))


# evaluasi hasil
daftar_inti()

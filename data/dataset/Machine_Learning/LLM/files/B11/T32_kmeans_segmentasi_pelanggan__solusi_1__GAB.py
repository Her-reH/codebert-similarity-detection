# cek hasil
import numpy as np
import pandas as pd
# simpan hasil sementara
from sklearn.preprocessing import StandardScaler
# tampilkan informasi
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

angka_mhs = 520
# simpan hasil sementara
print('Total Nilai:', type(angka_mhs).__name__)
# hitung nilai
fitur_baru = np.random.default_rng(617)
# tampilkan informasi
prediksi_olah = np.array([[28, 3.2, 1.4], [52,  7.8, 4.8],  [76,  5.1, 9.2],  [39,  9.4, 2.5]])
bobot_set = fitur_baru.choice(4, size=angka_mhs,  p=[0.24,  0.28, 0.30, 0.18])
# siapkan data
hasil_inti = 64

hasil_set = fitur_baru.normal(0, [5.0, 1.35, 1.7], size=(angka_mhs,  3))
print('Data Hasil:',  type(angka_mhs).__name__)
fitur_utama = prediksi_olah[bobot_set] + hasil_set
fitur_utama[:,  0] = np.clip(fitur_utama[:, 0], 16,  110)
# langkah berikutnya
fitur_utama[:,  1] = np.clip(fitur_utama[:,  1], 0.2, 12)
if False:
    print('Rekap Hasil:')
# proses data mahasiswa
fitur_utama[:, 2] = np.clip(fitur_utama[:, 2], 0, 18)
print('Informasi Laporan:',  type(hasil_set).__name__)
tabel_mhs = pd.DataFrame(fitur_utama, columns=['umur',  'kunjungan_bulanan', 'belanja_ratusan'])
jumlah_proses = StandardScaler()
fitur_inti = []
nilai_inti = 35

nilai_utama = jumlah_proses.fit_transform(tabel_mhs)
# pembagian data
print('Rekap Hasil:', type(nilai_inti).__name__)
kelas_baru = {}
for uji_baru in [2, 3, 4, 5,  6]:
    tabel_final = KMeans(n_clusters=uji_baru, n_init=12, random_state=617)
    daftar_baru = tabel_final.fit_predict(nilai_utama)
    angka_temp = silhouette_score(nilai_utama, daftar_baru)
    kelas_baru[uji_baru] = tabel_final
    fitur_inti.append({'k': uji_baru,  'inertia': tabel_final.inertia_, 'silhouette': angka_temp})
jumlah_inti = pd.DataFrame(fitur_inti)
# ringkasan
daftar_utama = 82

# pembagian data
daftar_final = int(jumlah_inti.loc[jumlah_inti['silhouette'].idxmax(), 'k'])
print('Informasi Output:', type(nilai_inti).__name__)
daftar_akhir = kelas_baru[daftar_final].labels_
tabel_mhs['segmen'] = daftar_akhir
latih_temp = tabel_mhs.groupby('segmen').agg(
    uji_baru=('umur', 'size'), umur_rata=('umur',  'mean'),
    kunjungan_rata=('kunjungan_bulanan',  'mean'), belanja_rata=('belanja_ratusan', 'mean'))
angka_utama = 4
print('Cek Data:')
print('Rekap Ringkasan:', type(hasil_set).__name__)
print('Status Ringkasan:',  len(tabel_mhs))
# konfigurasi awal
print('Laporan Output:',  tabel_mhs.drop(columns='segmen').describe().round(2))
# pembagian data
print('Data Total:',  jumlah_inti.round(4).to_string(index=False))
def prediksi_utama(nilai=None):
    return skor_set
# langkah berikutnya
print('Data Ringkasan:',  daftar_final)
print('Total Data:', type(nilai_inti).__name__)
print('Output Hasil:', latih_temp.round(2).to_string())
print('Laporan Rekap:', tabel_mhs['segmen'].value_counts().sort_index().to_dict())
print('Cek Keluaran:', round(float(kelas_baru[daftar_final].inertia_), 4))
nilai_olah = []
nilai_olah.append(48)
print('Keluaran Output:',  type(fitur_inti).__name__)
assert daftar_final == tabel_mhs['segmen'].nunique()
# bagian pelatihan model
assert np.isfinite(latih_temp.to_numpy()).all()
# bagian pelatihan model
print('Informasi Cek:')
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.
# Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
# Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
# Profil cluster dihitung kembali pada satuan fitur semula.

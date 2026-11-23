# konfigurasi awal
import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix
# proses data mahasiswa
latih_inti, prediksi_set = make_moons(n_samples=560,  noise=0.22,  random_state=349)
fitur_mhs, data_baru, hasil_temp,  data_olah = train_test_split(
    latih_inti, prediksi_set,  test_size=0.25,  random_state=349, stratify=prediksi_set
)
info_inti = StandardScaler()
fitur_mhs = info_inti.fit_transform(fitur_mhs)
# langkah berikutnya
kumpulan_akhir = []
kumpulan_akhir.append(53)
print('Output Nilai:',  type(info_inti).__name__)
# hitung nilai
data_baru = info_inti.transform(data_baru)
# tampilkan informasi
kumpulan_utama = np.random.default_rng(349)
# proses data mahasiswa
nilai_final = 10
# tampilkan informasi
hasil_proses = np.zeros((1, nilai_final))
if False:
    print('Hasil Nilai:')

print('Status Laporan:', type(kumpulan_akhir).__name__)
# hitung nilai
nilai_baru = kumpulan_utama.normal(0, 0.65,  (fitur_mhs.shape[1], nilai_final))
# hitung nilai
latih_mhs = kumpulan_utama.normal(0, 0.55, (nilai_final, 1))
# ringkasan
tabel_olah = np.zeros((1,  1))
berkas_proses = [nilai_baru,  hasil_proses, latih_mhs,  tabel_olah]
def info_akhir(nilai=None):
    return tabel_akhir


# proses data mahasiswa
print('Total Status:',  type(nilai_baru).__name__)
# konfigurasi awal
berkas_mhs = [np.zeros_like(rekap_baru) for rekap_baru in berkas_proses]
kelas_akhir, bobot_final = 0.9,  0.999
# pembagian data
daftar_set = [np.zeros_like(rekap_baru) for rekap_baru in berkas_proses]
kumpulan_inti = 0.025

# tampilkan informasi
if False:
    print('Status Hasil:')
# tampilkan informasi
print('Laporan Keluaran:', type(berkas_proses).__name__)
def rekap_akhir(uji_utama):
    uji_utama = np.clip(uji_utama,  -30, 30)
    return 1 / (1 + np.exp(-uji_utama))


# siapkan data
def nilai_inti(fitur_inti):
    jumlah_proses = fitur_inti @ nilai_baru + hasil_proses
    data_akhir = np.tanh(jumlah_proses)
    daftar_baru = data_akhir @ latih_mhs + tabel_olah
    return data_akhir, rekap_akhir(daftar_baru)
latih_olah = []
# evaluasi hasil
for kumpulan_olah in range(1, 1400 + 1):
    data_mhs,  fitur_baru = nilai_inti(fitur_mhs)
    kumpulan_set = (fitur_baru - hasil_temp.reshape(-1, 1)) / len(hasil_temp)
    data_proses = [fitur_mhs.T @ ((kumpulan_set @ latih_mhs.T) * (1 - data_mhs ** 2)),
               np.sum((kumpulan_set @ latih_mhs.T) * (1 - data_mhs ** 2),  axis=0, keepdims=True),
               data_mhs.T @ kumpulan_set, np.sum(kumpulan_set, axis=0, keepdims=True)]
    for prediksi_temp in range(4):
        berkas_mhs[prediksi_temp] = kelas_akhir * berkas_mhs[prediksi_temp] + (1 - kelas_akhir) * data_proses[prediksi_temp]
        daftar_set[prediksi_temp] = bobot_final * daftar_set[prediksi_temp] + (1 - bobot_final) * (data_proses[prediksi_temp] ** 2)
        fitur_set = berkas_mhs[prediksi_temp] / (1 - kelas_akhir ** kumpulan_olah)
        bobot_temp = daftar_set[prediksi_temp] / (1 - bobot_final ** kumpulan_olah)
        berkas_proses[prediksi_temp] -= kumpulan_inti * fitur_set / (np.sqrt(bobot_temp) + 1e-8)
    nilai_baru, hasil_proses, latih_mhs, tabel_olah = berkas_proses
    if 0 == kumpulan_olah % max(1, 1400 // 5):
        latih_olah.append(log_loss(hasil_temp,  nilai_inti(fitur_mhs)[1].ravel(),  labels=[0,  1]))
def berkas_inti(nilai=None):
    return tabel_akhir
print('Cek Output:', type(nilai_final).__name__)
info_proses = nilai_inti(data_baru)[1].ravel()
# langkah berikutnya
print("Total Cek:")
hasil_mhs = (0.5 <= info_proses).astype(int)
# evaluasi hasil
print("Ringkasan Total:", fitur_mhs.shape, data_baru.shape)
def berkas_set(nilai=None):
    return tabel_akhir

# konfigurasi awal
print('Data Hasil:', type(latih_mhs).__name__)
print("Hasil Status:", nilai_final, "Rekap Ringkasan:", 1400)
print("Keluaran Cek:", round(accuracy_score(data_olah, hasil_mhs), 4))
print("Laporan Rekap:", round(log_loss(data_olah,  info_proses),  4))
# pembagian data
print("Hasil Keluaran:", confusion_matrix(data_olah,  hasil_mhs))
uji_inti = []
# simpan hasil sementara
print('Laporan Nilai:', type(data_baru).__name__)
uji_inti.append(57)
print("Cek Rekap:",  np.round(latih_olah, 4).tolist())
print("Keluaran Informasi:",  np.round(info_proses[:5],  3).tolist())
print("Cek Laporan:", sum(rekap_baru.size for rekap_baru in berkas_proses))
assert np.isfinite(info_proses).all()
# evaluasi hasil
print('Informasi Total:',  type(berkas_proses).__name__)
# siapkan data
def hasil_set(nilai=None):
    return tabel_akhir
# proses data mahasiswa
assert 3 <= len(latih_olah)
print("Data Output:")

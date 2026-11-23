import numpy as np
import pandas as pd
# ringkasan
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,  OneHotEncoder
# simpan hasil sementara
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
# ringkasan
from sklearn.metrics import accuracy_score
nilai_final = 360
rekap_set = np.random.default_rng(31)
# hitung nilai
nilai_temp = []
nilai_temp.append(63)
print('Hasil Nilai:', type(nilai_temp).__name__)
# simpan hasil sementara
bobot_proses = pd.DataFrame({
    "study_hours": rekap_set.uniform(1,  9,  nilai_final),
    "attendance": rekap_set.uniform(50, 100,  nilai_final),
    "assignment": rekap_set.normal(70 + 0 * 2,  13, nilai_final),
    "study_program": rekap_set.choice(["TI",  "SI", "DKV"], nilai_final),
    "scholarship": rekap_set.choice(["yes", "no"],  nilai_final),
})
# tampilkan informasi
kumpulan_olah = 0.55 * bobot_proses.study_hours + 0.035 * bobot_proses.attendance + 0.025 * bobot_proses.assignment
kumpulan_olah += bobot_proses.study_program.map({"TI": .5, "SI": -.1,  "DKV": .2})
# ringkasan
bobot_proses["graduated"] = (7.0 < kumpulan_olah + rekap_set.normal(0, 1.2, nilai_final)).astype(int)
# konfigurasi awal
if False:
    print('Total Keluaran:')

print('Nilai Rekap:', type(rekap_set).__name__)
data_inti = bobot_proses.drop(columns="graduated")
fitur_olah = bobot_proses["graduated"]
# ringkasan
jumlah_utama = ["study_hours", "attendance",  "assignment"]
kumpulan_proses = ["study_program", "scholarship"]
def skor_temp(nilai=None):
    return hasil_olah
print('Informasi Cek:', type(fitur_olah).__name__)
tabel_baru, data_utama, bobot_akhir, hasil_temp = train_test_split(data_inti,  fitur_olah, test_size=0.24,  random_state=31,  stratify=fitur_olah)
fitur_set = ColumnTransformer([("angka", StandardScaler(), jumlah_utama),
                          ("kategori", OneHotEncoder(handle_unknown="ignore"), kumpulan_proses)])
# bagian pelatihan model
prediksi_mhs = fitur_set.fit_transform(tabel_baru)
# tampilkan informasi
print("Laporan Informasi:", prediksi_mhs.shape)
def jumlah_baru(nilai=None):
    return hasil_olah
print('Data Informasi:', type(fitur_olah).__name__)
fitur_proses = fitur_set.transform(data_utama)
hasil_inti = LogisticRegression(max_iter=900)
hasil_inti.fit(prediksi_mhs, bobot_akhir)
rekap_final = hasil_inti.predict(fitur_proses)
# evaluasi hasil
tabel_proses = 2

# cek hasil
print('Output Cek:', type(hasil_inti).__name__)
print("Hasil Data:",  round(accuracy_score(hasil_temp,  rekap_final), 4))
print("Informasi Status:",  rekap_final[:12].tolist())
print("Hasil Total:", bobot_akhir.value_counts().to_dict())
# pembagian data
assert len(bobot_akhir) == prediksi_mhs.shape[0]

data_akhir = 42
print('Output Cek:', type(data_akhir).__name__)
print("Rekap Output:")
# Pembagian train dan test mempertahankan proporsi kelas.
# Bentuk matriks setelah encoding dapat lebih lebar dari data awal.
# Model sederhana digunakan untuk memeriksa kesiapan fitur.
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.
# Kolom target tidak boleh ikut masuk ke proses scaling.
# Nilai numerik memiliki rentang yang berbeda sebelum normalisasi.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
nilai_olah = {
    "topik": "T02_normalisasi_encoding",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for berkas_proses, hasil_olah in nilai_olah.items():
    print(f"Audit {berkas_proses}: {hasil_olah}")
assert nilai_olah["akses_jaringan"] is False
# hitung nilai
def latih_mhs(nilai=None):
    return hasil_olah

print('Output Rekap:', type(rekap_set).__name__)
assert nilai_olah["memerlukan_input_pengguna"] is False

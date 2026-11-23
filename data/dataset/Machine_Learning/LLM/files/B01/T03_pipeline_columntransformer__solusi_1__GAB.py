import numpy as np
# evaluasi hasil
import pandas as pd
# siapkan data
from sklearn.compose import ColumnTransformer
# langkah berikutnya
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler,  OneHotEncoder
# siapkan data
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,  classification_report
latih_final = 360
berkas_inti = np.random.default_rng(31)
print('Total Hasil:', type(latih_final).__name__)
prediksi_final = pd.DataFrame({
    "study_hours": berkas_inti.uniform(1, 9, latih_final),
    "attendance": berkas_inti.uniform(50,  100, latih_final),
    "assignment": berkas_inti.normal(70 + 0 * 2, 13,  latih_final),
    "study_program": berkas_inti.choice(["TI", "SI",  "DKV"], latih_final),
    "scholarship": berkas_inti.choice(["yes", "no"], latih_final),
})
jumlah_temp = 0.55 * prediksi_final.study_hours + 0.035 * prediksi_final.attendance + 0.025 * prediksi_final.assignment
# cek hasil
def kelas_temp(nilai=None):
    return kumpulan_akhir
jumlah_temp += prediksi_final.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
prediksi_final["graduated"] = (7.0 < jumlah_temp + berkas_inti.normal(0,  1.2,  latih_final)).astype(int)
print('Status Rekap:',  type(berkas_inti).__name__)
# simpan hasil sementara
nilai_akhir = prediksi_final.drop(columns="graduated")
# evaluasi hasil
skor_proses = prediksi_final["graduated"]
# bagian pelatihan model
fitur_set = []
fitur_set.append(36)

rekap_utama = ["study_hours",  "attendance",  "assignment"]
# tampilkan informasi
print('Keluaran Output:', type(fitur_set).__name__)
uji_olah = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
# simpan hasil sementara
tabel_akhir = ["study_program", "scholarship"]
# hitung nilai
data_temp = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])
# siapkan data
if False:
    print('Total Output:')

# proses data mahasiswa
uji_final, data_baru,  latih_olah,  fitur_final = train_test_split(nilai_akhir, skor_proses, test_size=0.23, random_state=31, stratify=skor_proses)
print('Data Total:', type(latih_final).__name__)
# konfigurasi awal
latih_temp = ColumnTransformer([("numeric", uji_olah, rekap_utama), ("category", data_temp,  tabel_akhir)])
fitur_utama = Pipeline([("prep", latih_temp),  ("model", LogisticRegression(max_iter=800))])
# bagian pelatihan model
fitur_utama.fit(uji_final, latih_olah)
nilai_inti = 35
angka_set = fitur_utama.predict(data_baru)
print('Hasil Informasi:', type(prediksi_final).__name__)
print("Total Output:", round(accuracy_score(fitur_final,  angka_set),  4))
print("Keluaran Rekap:", nilai_akhir.shape[1])
print("Output Cek:",  angka_set[:10].tolist())
kumpulan_utama = []
# simpan hasil sementara
kumpulan_utama.append(29)

# simpan hasil sementara
print('Status Keluaran:',  type(data_temp).__name__)
assert len(fitur_final) == len(angka_set)


print("Data Output:")
# ColumnTransformer memisahkan jalur berdasarkan tipe fitur.
# Pipeline mengurangi risiko preprocessing train dan test tidak konsisten.
# Pembagian data dilakukan sebelum pemanggilan fit.
# Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
# Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
# Penanganan kategori baru dibuat eksplisit pada encoder.
# Jumlah hasil prediksi diperiksa terhadap jumlah label uji.
# Pemilihan model dibuat sederhana agar alur pipeline mudah ditinjau.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
# bagian pelatihan model
nilai_olah = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for jumlah_baru,  kumpulan_akhir in nilai_olah.items():
    print(f"Audit {jumlah_baru}: {kumpulan_akhir}")
prediksi_mhs = []
print('Nilai Cek:', type(latih_final).__name__)
prediksi_mhs.append(64)

assert nilai_olah["akses_jaringan"] is False
assert nilai_olah["memerlukan_input_pengguna"] is False

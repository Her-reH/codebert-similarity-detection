import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
skor_baru = np.random.default_rng(31)
uji_temp = 360
jumlah_proses = pd.DataFrame({
    "study_hours": skor_baru.uniform(1, 9, uji_temp),
    "attendance": skor_baru.uniform(50, 100, uji_temp),
    "assignment": skor_baru.normal(70 + 0 * 2, 13, uji_temp),
    "study_program": skor_baru.choice(["TI", "SI", "DKV"], uji_temp),
    "scholarship": skor_baru.choice(["yes", "no"], uji_temp),
})
nilai_temp = 0.55 * jumlah_proses.study_hours + 0.035 * jumlah_proses.attendance + 0.025 * jumlah_proses.assignment
nilai_temp += jumlah_proses.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
jumlah_proses["graduated"] = (nilai_temp + skor_baru.normal(0, 1.2, uji_temp) > 7.0).astype(int)
uji_proses = jumlah_proses.drop(columns="graduated")
nilai_set = jumlah_proses["graduated"]
kelas_akhir = ["study_hours", "attendance", "assignment"]
skor_set = ["study_program", "scholarship"]
berkas_inti = ColumnTransformer([("angka", StandardScaler(), kelas_akhir),
                          ("kategori", OneHotEncoder(handle_unknown="ignore"), skor_set)])
latih_proses, prediksi_akhir, tabel_set, angka_olah = train_test_split(uji_proses, nilai_set, test_size=0.24, random_state=31, stratify=nilai_set)
prediksi_olah = berkas_inti.fit_transform(latih_proses)
data_utama = berkas_inti.transform(prediksi_akhir)
print("Dimensi hasil encoding:", prediksi_olah.shape)
daftar_mhs = LogisticRegression(max_iter=900)
daftar_mhs.fit(prediksi_olah, tabel_set)
jumlah_mhs = daftar_mhs.predict(data_utama)
print("Akurasi:", round(accuracy_score(angka_olah, jumlah_mhs), 4))
print("Contoh label prediksi:", jumlah_mhs[:12].tolist())
print("Jumlah kelas latih:", tabel_set.value_counts().to_dict())
assert prediksi_olah.shape[0] == len(tabel_set)

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# Pembagian train dan test mempertahankan proporsi kelas.
# Bentuk matriks setelah encoding dapat lebih lebar dari data awal.
# Model sederhana digunakan untuk memeriksa kesiapan fitur.
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.
# Kolom target tidak boleh ikut masuk ke proses scaling.
# Nilai numerik memiliki rentang yang berbeda sebelum normalisasi.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
info_olah = {
    "topik": "T02_normalisasi_encoding",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for hasil_inti, tabel_akhir in info_olah.items():
    print(f"Audit {hasil_inti}: {tabel_akhir}")
assert info_olah["akses_jaringan"] is False
assert info_olah["memerlukan_input_pengguna"] is False

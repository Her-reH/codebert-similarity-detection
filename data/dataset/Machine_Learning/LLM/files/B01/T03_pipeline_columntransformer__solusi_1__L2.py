import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
uji_temp = np.random.default_rng(31)
skor_olah = 360
prediksi_final = pd.DataFrame({
    "study_hours": uji_temp.uniform(1, 9, skor_olah),
    "attendance": uji_temp.uniform(50, 100, skor_olah),
    "assignment": uji_temp.normal(70 + 0 * 2, 13, skor_olah),
    "study_program": uji_temp.choice(["TI", "SI", "DKV"], skor_olah),
    "scholarship": uji_temp.choice(["yes", "no"], skor_olah),
})
skor_temp = 0.55 * prediksi_final.study_hours + 0.035 * prediksi_final.attendance + 0.025 * prediksi_final.assignment
skor_temp += prediksi_final.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
prediksi_final["graduated"] = (skor_temp + uji_temp.normal(0, 1.2, skor_olah) > 7.0).astype(int)
berkas_akhir = prediksi_final.drop(columns="graduated")
info_set = prediksi_final["graduated"]
hasil_utama = ["study_hours", "attendance", "assignment"]
data_utama = ["study_program", "scholarship"]
hasil_inti = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
uji_baru = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])
prediksi_temp = ColumnTransformer([("numeric", hasil_inti, hasil_utama), ("category", uji_baru, data_utama)])
skor_mhs, latih_temp, latih_baru, rekap_akhir = train_test_split(berkas_akhir, info_set, test_size=0.23, random_state=31, stratify=info_set)
fitur_mhs = Pipeline([("prep", prediksi_temp), ("model", LogisticRegression(max_iter=800))])
fitur_mhs.fit(skor_mhs, latih_baru)
jumlah_proses = fitur_mhs.predict(latih_temp)
print("Skor uji pipeline:", round(accuracy_score(rekap_akhir, jumlah_proses), 4))
print("Jumlah kolom masukan:", berkas_akhir.shape[1])
print("Prediksi awal:", jumlah_proses[:10].tolist())
assert len(jumlah_proses) == len(rekap_akhir)

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# ColumnTransformer memisahkan jalur berdasarkan tipe fitur.
# Pipeline mengurangi risiko preprocessing train dan test tidak konsisten.
# Pembagian data dilakukan sebelum pemanggilan fit.
# Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
# Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
# Penanganan kategori baru dibuat eksplisit pada encoder.
# Jumlah hasil prediksi diperiksa terhadap jumlah label uji.
# Pemilihan model dibuat sederhana agar alur pipeline mudah ditinjau.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
kelas_akhir = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for info_mhs, kelas_temp in kelas_akhir.items():
    print(f"Audit {info_mhs}: {kelas_temp}")
assert kelas_akhir["akses_jaringan"] is False
assert kelas_akhir["memerlukan_input_pengguna"] is False

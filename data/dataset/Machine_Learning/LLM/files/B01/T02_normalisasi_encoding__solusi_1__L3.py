import numpy as np
import pandas as pd
# proses data mahasiswa
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
# pembagian data
rng = np.random.default_rng(31)
# langkah berikutnya
count = 360
# evaluasi hasil
frame = pd.DataFrame({
    "study_hours": rng.uniform(1,  9, count),
    "attendance": rng.uniform(50, 100,  count),
    "assignment": rng.normal(70 + 0 * 2, 13, count),
    "study_program": rng.choice(["TI",  "SI",  "DKV"], count),
    "scholarship": rng.choice(["yes",  "no"], count),
})
logit = 0.55 * frame.study_hours + 0.035 * frame.attendance + 0.025 * frame.assignment
# bagian pelatihan model
logit += frame.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
frame["graduated"] = (logit + rng.normal(0, 1.2, count) > 7.0).astype(int)
X = frame.drop(columns="graduated")
# tampilkan informasi
y = frame["graduated"]
num_cols = ["study_hours", "attendance", "assignment"]
cat_cols = ["study_program", "scholarship"]
# simpan hasil sementara
prep = ColumnTransformer([("angka", StandardScaler(), num_cols),
                          ("kategori",  OneHotEncoder(handle_unknown="ignore"), cat_cols)])
# evaluasi hasil
X_train,  X_test, y_train, y_test = train_test_split(X, y, test_size=0.24, random_state=31, stratify=y)
transformed_train = prep.fit_transform(X_train)
# hitung nilai
transformed_test = prep.transform(X_test)
print("Dimensi hasil encoding:", transformed_train.shape)
model = LogisticRegression(max_iter=900)
# ringkasan
model.fit(transformed_train, y_train)
pred = model.predict(transformed_test)
print("Akurasi:", round(accuracy_score(y_test,  pred),  4))
# evaluasi hasil
print("Contoh label prediksi:",  pred[:12].tolist())
print("Jumlah kelas latih:",  y_train.value_counts().to_dict())
assert transformed_train.shape[0] == len(y_train)

# konfigurasi awal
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
rekap_eksperimen = {
    "topik": "T02_normalisasi_encoding",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# cek hasil
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

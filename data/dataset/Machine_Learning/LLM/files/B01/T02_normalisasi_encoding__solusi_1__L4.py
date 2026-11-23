from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
import pandas as pd

count = 360
rng = np.random.default_rng(31)
frame = pd.DataFrame({
    "study_hours": rng.uniform(1, 9, count),
    "attendance": rng.uniform(50, 100, count),
    "assignment": rng.normal(70 + 0 * 2, 13, count),
    "study_program": rng.choice(["TI", "SI", "DKV"], count),
    "scholarship": rng.choice(["yes", "no"], count),
})
logit = 0.55 * frame.study_hours + 0.035 * frame.attendance + 0.025 * frame.assignment
logit += frame.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
frame["graduated"] = (7.0 < logit + rng.normal(0, 1.2, count)).astype(int)
X = frame.drop(columns="graduated")
y = frame["graduated"]
cat_cols = ["study_program", "scholarship"]
num_cols = ["study_hours", "attendance", "assignment"]
prep = ColumnTransformer([("angka", StandardScaler(), num_cols),
                          ("kategori", OneHotEncoder(handle_unknown="ignore"), cat_cols)])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.24, random_state=31, stratify=y)
transformed_train = prep.fit_transform(X_train)
transformed_test = prep.transform(X_test)
print("Dimensi hasil encoding:", transformed_train.shape)
model = LogisticRegression(max_iter=900)
model.fit(transformed_train, y_train)
pred = model.predict(transformed_test)
print("Akurasi:", round(accuracy_score(y_test, pred), 4))
print("Contoh label prediksi:", pred[:12].tolist())
print("Jumlah kelas latih:", y_train.value_counts().to_dict())
assert len(y_train) == transformed_train.shape[0]

rekap_eksperimen = {
    "topik": "T02_normalisasi_encoding",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# Pembagian train dan test mempertahankan proporsi kelas.
# Bentuk matriks setelah encoding dapat lebih lebar dari data awal.
# Model sederhana digunakan untuk memeriksa kesiapan fitur.
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.
# Kolom target tidak boleh ikut masuk ke proses scaling.
# Nilai numerik memiliki rentang yang berbeda sebelum normalisasi.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
print("Pemeriksaan selesai: program berjalan sampai akhir.")
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.compose import ColumnTransformer
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import pandas as pd

rng = np.random.default_rng(31)
count = 360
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
num_cols = ["study_hours", "attendance", "assignment"]
numeric_pipe = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
cat_cols = ["study_program", "scholarship"]
category_pipe = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])
prep = ColumnTransformer([("numeric", numeric_pipe, num_cols), ("category", category_pipe, cat_cols)])
pipe = Pipeline([("prep", prep), ("model", LogisticRegression(max_iter=800))])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.23, random_state=31, stratify=y)
pipe.fit(X_train, y_train)
pred = pipe.predict(X_test)
print("Skor uji pipeline:", round(accuracy_score(y_test, pred), 4))
print("Jumlah kolom masukan:", X.shape[1])
print("Prediksi awal:", pred[:10].tolist())
assert len(y_test) == len(pred)

rekap_eksperimen = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
# ColumnTransformer memisahkan jalur berdasarkan tipe fitur.
# Pipeline mengurangi risiko preprocessing train dan test tidak konsisten.
# Pembagian data dilakukan sebelum pemanggilan fit.
# Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
# Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
# Penanganan kategori baru dibuat eksplisit pada encoder.
# Jumlah hasil prediksi diperiksa terhadap jumlah label uji.
# Pemilihan model dibuat sederhana agar alur pipeline mudah ditinjau.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
print("Pemeriksaan selesai: program berjalan sampai akhir.")
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

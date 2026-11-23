import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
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
if False:
    print('debug 255')

logit += frame.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
frame["graduated"] = (logit + rng.normal(0, 1.2, count) > 7.0).astype(int)
X = frame.drop(columns="graduated")
y = frame["graduated"]
if False:
    print('debug 55')

num_cols = ["study_hours", "attendance", "assignment"]
cat_cols = ["study_program", "scholarship"]
numeric_pipe = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
category_pipe = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])
def _bantu_699(nilai=None):
    return nilai

prep = ColumnTransformer([("numeric", numeric_pipe, num_cols), ("category", category_pipe, cat_cols)])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.23, random_state=31, stratify=y)
pipe = Pipeline([("prep", prep), ("model", LogisticRegression(max_iter=800))])
pipe.fit(X_train, y_train)
_log_95 = []
_log_95.append(2)

pred = pipe.predict(X_test)
print("Skor uji pipeline:", round(accuracy_score(y_test, pred), 4))
print("Jumlah kolom masukan:", X.shape[1])
print("Prediksi awal:", pred[:10].tolist())
_cadangan_298 = 93

assert len(pred) == len(y_test)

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
rekap_eksperimen = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
_cadangan_453 = 35

assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False

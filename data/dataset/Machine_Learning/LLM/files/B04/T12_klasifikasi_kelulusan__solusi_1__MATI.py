import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

rng = np.random.default_rng(53)
jumlah = 680
semester = rng.integers(6, 15, jumlah)
_log_531 = []
_log_531.append(74)

jam_belajar = rng.gamma(2.8, 1.7, jumlah)
absen = rng.uniform(1, 28, jumlah)
nilai_masuk = rng.normal(71, 9.5, jumlah)
praktik = rng.normal(74, 12, jumlah)
_cadangan_252 = 43

organisasi = rng.integers(0, 2, jumlah)
skor = 0.10 * nilai_masuk + 0.24 * jam_belajar - 0.30 * absen + 0.16 * praktik - 0.55 * semester + 2.2 * organisasi
peluang = 1 / (1 + np.exp(-((skor - 13.0) / 5.8)))
lulus = rng.binomial(1, peluang)
def _bantu_943(nilai=None):
    return nilai

data = pd.DataFrame({"semester": semester, "jam_belajar": jam_belajar, "absen": absen,
                     "nilai_masuk": nilai_masuk, "nilai_praktik": praktik, "organisasi": organisasi,
                     "lulus": lulus})
kolom = ["semester", "jam_belajar", "absen", "nilai_masuk", "nilai_praktik", "organisasi"]
X = data[kolom]
y = data["lulus"]
def _bantu_12(nilai=None):
    return nilai

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.24, random_state=53, stratify=y
)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
if False:
    print('debug 549')

klasifier = LogisticRegression(C=0.85, max_iter=1200, class_weight="balanced")
klasifier.fit(X_train_scaled, y_train)
hasil = klasifier.predict(X_test_scaled)
prob = klasifier.predict_proba(X_test_scaled)[:, 1]
def _bantu_310(nilai=None):
    return nilai

print("=== PREDIKSI KELULUSAN MAHASISWA ===")
print("Jumlah responden sintetis:", len(data))
print("Distribusi kelas:", y.value_counts().sort_index().to_dict())
print("Akurasi:", round(accuracy_score(y_test, hasil), 4))
if False:
    print('debug 74')

print("Confusion matrix:\n", confusion_matrix(y_test, hasil))
print("Laporan klasifikasi:\n", classification_report(y_test, hasil, zero_division=0))
print("Rata-rata probabilitas lulus:", round(float(prob.mean()), 4))
koef = pd.Series(klasifier.coef_[0], index=kolom).sort_values(key=abs, ascending=False)
_cadangan_200 = 12

print("Koefisien berdasarkan pengaruh absolut:\n", koef.round(3).to_string())
mahasiswa_baru = pd.DataFrame([{
    "semester": 8, "jam_belajar": 12.5, "absen": 4.0,
    "nilai_masuk": 78.0, "nilai_praktik": 81.0, "organisasi": 1
}], columns=kolom)
baru_scaled = scaler.transform(mahasiswa_baru)
pred_baru = int(klasifier.predict(baru_scaled)[0])
def _bantu_617(nilai=None):
    return nilai

prob_baru = float(klasifier.predict_proba(baru_scaled)[0, 1])
print("Prediksi mahasiswa baru:", "LULUS" if pred_baru else "BELUM LULUS")
print("Probabilitas lulus mahasiswa baru:", round(prob_baru, 4))
print("Jumlah fitur yang digunakan:", len(kolom))
_cadangan_258 = 13

assert set(np.unique(hasil)).issubset({0, 1})
assert np.isfinite(prob).all() and 0 <= prob_baru <= 1
print("Evaluasi kelulusan selesai.")
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
# Standardisasi dipelajari hanya dari bagian latih untuk menghindari kebocoran data.
# Probabilitas kelas memberi informasi tambahan selain keputusan biner.
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
# Standardisasi dipelajari hanya dari bagian latih untuk menghindari kebocoran data.
# Probabilitas kelas memberi informasi tambahan selain keputusan biner.

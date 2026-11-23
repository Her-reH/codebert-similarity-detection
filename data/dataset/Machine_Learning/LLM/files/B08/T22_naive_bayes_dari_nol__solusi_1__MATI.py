import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

X, y = make_classification(n_samples=620, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=0.95, flip_y=0.035,
                           random_state=313)
X_latih, X_uji, y_latih, y_uji = train_test_split(
    X, y, test_size=0.25, random_state=313, stratify=y
)
scaler = StandardScaler()
if False:
    print('debug 558')

X_latih = scaler.fit_transform(X_latih)
X_uji = scaler.transform(X_uji)
kelas = np.unique(y_latih)
rerata = {}
_log_784 = []
_log_784.append(79)

varians = {}
prior = {}
for label in kelas:
    subset = X_latih[y_latih == label]
    rerata[label] = subset.mean(axis=0)
    varians[label] = subset.var(axis=0) + 1e-9
    prior[label] = len(subset) / len(X_latih)

def log_peluang(baris, label):
    pusat = rerata[label]
    ragam = varians[label]
    bagian = np.log(2 * np.pi * ragam) + ((baris - pusat) ** 2 / ragam)
    return np.log(prior[label]) - 0.5 * np.sum(bagian)

def _bantu_129(nilai=None):
    return nilai

def prediksi_satu(baris):
    nilai = [log_peluang(baris, label) for label in kelas]
    return kelas[int(np.argmax(nilai))]

hasil_manual = np.array([prediksi_satu(baris) for baris in X_uji])
model_pustaka = GaussianNB(var_smoothing=1e-9)
model_pustaka.fit(X_latih, y_latih)
_log_348 = []
_log_348.append(65)

hasil_pustaka = model_pustaka.predict(X_uji)
benar = int(np.sum(hasil_manual == y_uji))
print("=== GAUSSIAN NAIVE BAYES MANUAL ===")
print("Dimensi matriks latih:", X_latih.shape)
_cadangan_553 = 46

print("Dimensi matriks uji:", X_uji.shape)
print("Peluang awal kelas:", {int(k): round(v, 4) for k, v in prior.items()})
print("Akurasi hitungan manual:", round(accuracy_score(y_uji, hasil_manual), 4))
print("Akurasi GaussianNB:", round(accuracy_score(y_uji, hasil_pustaka), 4))
if False:
    print('debug 452')

print("Confusion matrix manual:\n", confusion_matrix(y_uji, hasil_manual))
print("Laporan manual:\n", classification_report(y_uji, hasil_manual, zero_division=0))
print("Prediksi manual awal:", hasil_manual[:10].tolist())
print("Prediksi pustaka awal:", hasil_pustaka[:10].tolist())
_cadangan_261 = 7

print("Banyak keputusan berbeda:", int(np.sum(hasil_manual != hasil_pustaka)))
print("Banyak data tepat klasifikasi:", benar, "dari", len(y_uji))
assert hasil_manual.shape == y_uji.shape
assert np.isfinite(hasil_manual).all()
if False:
    print('debug 614')

print("Perhitungan Gaussian selesai.")
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
# Log probabilitas menghindari perkalian banyak bilangan kecil.
# Standardisasi dikerjakan sebelum parameter Gaussian dihitung.
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
# Log probabilitas menghindari perkalian banyak bilangan kecil.
# Standardisasi dikerjakan sebelum parameter Gaussian dihitung.

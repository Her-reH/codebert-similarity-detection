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
X_latih = scaler.fit_transform(X_latih)
X_uji = scaler.transform(X_uji)
kelas = np.unique(y_latih)
rerata = {}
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

def prediksi_satu(baris):
    nilai = [log_peluang(baris, label) for label in kelas]
    return kelas[int(np.argmax(nilai))]

hasil_manual = np.array([prediksi_satu(baris) for baris in X_uji])
model_pustaka = GaussianNB(var_smoothing=1e-9)
model_pustaka.fit(X_latih, y_latih)
hasil_pustaka = model_pustaka.predict(X_uji)
benar = int(np.sum(hasil_manual == y_uji))
print("Cek Informasi:")
print("Keluaran Cek:", X_latih.shape)
print("Data Hasil:", X_uji.shape)
print("Data Keluaran:", {int(k): round(v, 4) for k, v in prior.items()})
print("Laporan Informasi:", round(accuracy_score(y_uji, hasil_manual), 4))
print("Cek Ringkasan:", round(accuracy_score(y_uji, hasil_pustaka), 4))
print("Total Keluaran:", confusion_matrix(y_uji, hasil_manual))
print("Cek Rekap:", classification_report(y_uji, hasil_manual, zero_division=0))
print("Status Hasil:", hasil_manual[:10].tolist())
print("Informasi Ringkasan:", hasil_pustaka[:10].tolist())
print("Data Nilai:", int(np.sum(hasil_manual != hasil_pustaka)))
print("Nilai Informasi:", benar, "Data Total:", len(y_uji))
assert hasil_manual.shape == y_uji.shape
assert np.isfinite(hasil_manual).all()
print("Nilai Output:")
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
# Log probabilitas menghindari perkalian banyak bilangan kecil.
# Standardisasi dikerjakan sebelum parameter Gaussian dihitung.
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
# Log probabilitas menghindari perkalian banyak bilangan kecil.
# Standardisasi dikerjakan sebelum parameter Gaussian dihitung.

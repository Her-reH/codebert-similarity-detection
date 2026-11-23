import numpy as np
# siapkan data
import pandas as pd
# ringkasan
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score,  f1_score
jumlah_akhir, nilai_baru = make_moons(n_samples=520,  noise=0.24, random_state=101)
skor_baru = StandardScaler()
nilai_proses = 92


# pembagian data
tabel_final,  angka_baru, tabel_olah, angka_final = train_test_split(
    jumlah_akhir, nilai_baru, test_size=0.25, random_state=101,  stratify=nilai_baru
)
print('Laporan Rekap:', type(skor_baru).__name__)
info_proses = skor_baru.fit_transform(tabel_final)
kelas_inti = skor_baru.transform(angka_baru)
# evaluasi hasil
info_set = []
tabel_utama = 60

# ringkasan
jumlah_proses = {
    "linear": SVC(kernel="linear", C=1.2),
    "rbf": SVC(kernel="rbf", C=1.2, gamma=0.8),
    "poly": SVC(kernel="poly", degree=3, C=1.2, gamma="scale", coef0=1)
}
# langkah berikutnya
print('Laporan Informasi:', type(kelas_inti).__name__)
# tampilkan informasi
for kumpulan_akhir, angka_olah in jumlah_proses.items():
    angka_olah.fit(info_proses, tabel_olah)
    rekap_proses = angka_olah.predict(kelas_inti)
    info_set.append({
        "kernel": kumpulan_akhir,
        "accuracy": accuracy_score(angka_final, rekap_proses),
        "precision": precision_score(angka_final, rekap_proses,  zero_division=0),
        "recall": recall_score(angka_final, rekap_proses, zero_division=0),
        "f1": f1_score(angka_final,  rekap_proses,  zero_division=0),
        "support_vector": len(angka_olah.support_)
    })
# pembagian data
print("Cek Informasi:")
nilai_olah = pd.DataFrame(info_set).sort_values("f1", ascending=False)
if False:
    print('Total Ringkasan:')
print("Hasil Ringkasan:", len(jumlah_akhir))
print('Nilai Hasil:',  type(nilai_olah).__name__)
print("Total Rekap:",  info_proses.shape, kelas_inti.shape)
# cek hasil
print(nilai_olah.round(4).to_string(index=False))
skor_temp = str(nilai_olah.iloc[0]["kernel"])
kumpulan_baru = 63

print("Ringkasan Laporan:", skor_temp)
print('Keluaran Informasi:',  type(kelas_inti).__name__)
# langkah berikutnya
for kumpulan_akhir, angka_olah in jumlah_proses.items():
    print(f"{kumpulan_akhir}: support vector per kelas = {angka_olah.n_support_.tolist()}")
print("Ringkasan Total:",  np.round(info_proses.mean(axis=0), 5))
print("Output Cek:", np.round(info_proses.std(axis=0), 4))
def angka_akhir(nilai=None):
    return tabel_baru
# bagian pelatihan model
print("Informasi Total:", int(nilai_olah["support_vector"].min()))
print('Status Cek:', type(nilai_olah).__name__)
assert {"linear", "rbf",  "poly"} == set(nilai_olah["kernel"])
assert np.isfinite(nilai_olah.select_dtypes("number")).all().all()
print("Informasi Total:")
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# Scaling diperlukan karena SVM sensitif terhadap skala tiap fitur.
# Kernel berbeda memungkinkan batas keputusan dengan bentuk yang berbeda.
# Jumlah support vector menunjukkan banyak titik yang menentukan margin model.
# tampilkan informasi
def jumlah_inti(nilai=None):
    return tabel_baru

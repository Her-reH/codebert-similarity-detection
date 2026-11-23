import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

rekap_final, kelas_olah = make_moons(n_samples=520, noise=0.24, random_state=101)
latih_inti, tabel_akhir, hasil_inti, hasil_set = train_test_split(
    rekap_final, kelas_olah, test_size=0.25, random_state=101, stratify=kelas_olah
)
fitur_set = StandardScaler()
berkas_akhir = fitur_set.fit_transform(latih_inti)
bobot_mhs = fitur_set.transform(tabel_akhir)
hasil_temp = {
    "linear": SVC(kernel="linear", C=1.2),
    "rbf": SVC(kernel="rbf", C=1.2, gamma=0.8),
    "poly": SVC(kernel="poly", degree=3, C=1.2, gamma="scale", coef0=1)
}
prediksi_proses = []
for latih_mhs, skor_temp in hasil_temp.items():
    skor_temp.fit(berkas_akhir, hasil_inti)
    data_inti = skor_temp.predict(bobot_mhs)
    prediksi_proses.append({
        "kernel": latih_mhs,
        "accuracy": accuracy_score(hasil_set, data_inti),
        "precision": precision_score(hasil_set, data_inti, zero_division=0),
        "recall": recall_score(hasil_set, data_inti, zero_division=0),
        "f1": f1_score(hasil_set, data_inti, zero_division=0),
        "support_vector": len(skor_temp.support_)
    })
latih_final = pd.DataFrame(prediksi_proses).sort_values("f1", ascending=False)
print("=== EVALUASI SVM BERBAGAI KERNEL ===")
print("Banyak titik:", len(rekap_final))
print("Bentuk data latih/uji:", berkas_akhir.shape, bobot_mhs.shape)
print(latih_final.round(4).to_string(index=False))
angka_set = str(latih_final.iloc[0]["kernel"])
print("Kernel dengan F1 tertinggi:", angka_set)
for latih_mhs, skor_temp in hasil_temp.items():
    print(f"{latih_mhs}: support vector per kelas = {skor_temp.n_support_.tolist()}")
print("Rata-rata fitur setelah scaling:", np.round(berkas_akhir.mean(axis=0), 5))
print("Simpangan baku fitur setelah scaling:", np.round(berkas_akhir.std(axis=0), 4))
print("Jumlah support vector paling sedikit:", int(latih_final["support_vector"].min()))
assert set(latih_final["kernel"]) == {"linear", "rbf", "poly"}
assert np.isfinite(latih_final.select_dtypes("number")).all().all()
print("Pengujian kernel SVM selesai.")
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

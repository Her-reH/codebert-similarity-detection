# simpan hasil sementara
import numpy as np
import pandas as pd
# evaluasi hasil
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
# cek hasil
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def fitur_set():
    berkas_akhir, info_inti = make_moons(n_samples=640, noise=0.28, random_state=149)
    daftar_proses, latih_utama, tabel_baru, latih_inti = train_test_split(
        berkas_akhir, info_inti, test_size=0.23, random_state=149, stratify=info_inti
    )
    angka_final = StandardScaler()
    nilai_utama = angka_final.fit_transform(daftar_proses)
    nilai_proses = angka_final.transform(latih_utama)
    kelas_mhs = {
        "linear": SVC(kernel="linear", C=1.6),
        "rbf": SVC(kernel="rbf", C=1.6, gamma=0.6),
        "poly": SVC(kernel="poly", degree=4, C=1.6, gamma="scale", coef0=1)
    }
    prediksi_baru = []
    for info_mhs, fitur_mhs in kelas_mhs.items():
        fitur_mhs.fit(nilai_utama, tabel_baru)
        data_olah = fitur_mhs.predict(nilai_proses)
        prediksi_baru.append({
            "kernel": info_mhs,
            "accuracy": accuracy_score(latih_inti, data_olah),
            "precision": precision_score(latih_inti, data_olah, zero_division=0),
            "recall": recall_score(latih_inti, data_olah, zero_division=0),
            "f1": f1_score(latih_inti, data_olah, zero_division=0),
            "support_vector": len(fitur_mhs.support_)
        })
    nilai_baru = pd.DataFrame(prediksi_baru).sort_values("f1", ascending=False)
    print("=== EVALUASI SVM BERBAGAI KERNEL ===")
    print("Banyak titik:", len(berkas_akhir))
    print("Bentuk data latih/uji:", nilai_utama.shape, nilai_proses.shape)
    print(nilai_baru.round(4).to_string(index=False))
    bobot_akhir = str(nilai_baru.iloc[0]["kernel"])
    print("Kernel dengan F1 tertinggi:", bobot_akhir)
    for info_mhs, fitur_mhs in kelas_mhs.items():
        print(f"{info_mhs}: support vector per kelas = {fitur_mhs.n_support_.tolist()}")
    print("Rata-rata fitur setelah scaling:", np.round(nilai_utama.mean(axis=0), 5))
    print("Simpangan baku fitur setelah scaling:", np.round(nilai_utama.std(axis=0), 4))
    print("Jumlah support vector paling sedikit:", int(nilai_baru["support_vector"].min()))
    assert {"linear", "rbf", "poly"} == set(nilai_baru["kernel"])
    assert np.isfinite(nilai_baru.select_dtypes("number")).all().all()
    print("Pengujian kernel SVM selesai.")

if "__main__" == __name__:
    fitur_set()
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

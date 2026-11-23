import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def skor_temp():
    rekap_final, hasil_set = make_moons(n_samples=640, noise=0.28, random_state=149)
    latih_inti, tabel_akhir, tabel_proses, hasil_inti = train_test_split(
        rekap_final, hasil_set, test_size=0.23, random_state=149, stratify=hasil_set
    )
    bobot_mhs = StandardScaler()
    kelas_olah = bobot_mhs.fit_transform(latih_inti)
    berkas_akhir = bobot_mhs.transform(tabel_akhir)
    angka_set = {
        "linear": SVC(kernel="linear", C=1.6),
        "rbf": SVC(kernel="rbf", C=1.6, gamma=0.6),
        "poly": SVC(kernel="poly", degree=4, C=1.6, gamma="scale", coef0=1)
    }
    prediksi_proses = []
    for hasil_temp, latih_mhs in angka_set.items():
        latih_mhs.fit(kelas_olah, tabel_proses)
        latih_final = latih_mhs.predict(berkas_akhir)
        prediksi_proses.append({
            "kernel": hasil_temp,
            "accuracy": accuracy_score(hasil_inti, latih_final),
            "precision": precision_score(hasil_inti, latih_final, zero_division=0),
            "recall": recall_score(hasil_inti, latih_final, zero_division=0),
            "f1": f1_score(hasil_inti, latih_final, zero_division=0),
            "support_vector": len(latih_mhs.support_)
        })
    fitur_set = pd.DataFrame(prediksi_proses).sort_values("f1", ascending=False)
    print("=== EVALUASI SVM BERBAGAI KERNEL ===")
    print("Banyak titik:", len(rekap_final))
    print("Bentuk data latih/uji:", kelas_olah.shape, berkas_akhir.shape)
    print(fitur_set.round(4).to_string(index=False))
    data_inti = str(fitur_set.iloc[0]["kernel"])
    print("Kernel dengan F1 tertinggi:", data_inti)
    for hasil_temp, latih_mhs in angka_set.items():
        print(f"{hasil_temp}: support vector per kelas = {latih_mhs.n_support_.tolist()}")
    print("Rata-rata fitur setelah scaling:", np.round(kelas_olah.mean(axis=0), 5))
    print("Simpangan baku fitur setelah scaling:", np.round(kelas_olah.std(axis=0), 4))
    print("Jumlah support vector paling sedikit:", int(fitur_set["support_vector"].min()))
    assert set(fitur_set["kernel"]) == {"linear", "rbf", "poly"}
    assert np.isfinite(fitur_set.select_dtypes("number")).all().all()
    print("Pengujian kernel SVM selesai.")

if __name__ == "__main__":
    skor_temp()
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

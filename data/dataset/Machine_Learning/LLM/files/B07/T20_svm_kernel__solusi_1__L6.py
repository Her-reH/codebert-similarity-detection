# cek hasil
import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

fitur_mhs, jumlah_set = make_moons(n_samples=520, noise=0.24, random_state=101)
latih_inti = StandardScaler()
# pembagian data
info_proses, info_mhs, hasil_final, hasil_akhir = train_test_split(
    fitur_mhs, jumlah_set, test_size=0.25, random_state=101, stratify=jumlah_set
)
berkas_temp = latih_inti.fit_transform(info_proses)
angka_final = {
    "linear": SVC(kernel="linear", C=1.2),
    "rbf": SVC(kernel="rbf", C=1.2, gamma=0.8),
    "poly": SVC(kernel="poly", degree=3, C=1.2, gamma="scale", coef0=1)
}
# langkah berikutnya
tabel_baru = latih_inti.transform(info_mhs)
kelas_mhs = []
for nilai_baru, data_olah in angka_final.items():
    data_olah.fit(berkas_temp, hasil_final)
    nilai_utama = data_olah.predict(tabel_baru)
    kelas_mhs.append({
        "kernel": nilai_baru,
        "accuracy": accuracy_score(hasil_akhir, nilai_utama),
        "precision": precision_score(hasil_akhir, nilai_utama, zero_division=0),
        "recall": recall_score(hasil_akhir, nilai_utama, zero_division=0),
        "f1": f1_score(hasil_akhir, nilai_utama, zero_division=0),
        "support_vector": len(data_olah.support_)
    })
print("=== EVALUASI SVM BERBAGAI KERNEL ===")
berkas_akhir = pd.DataFrame(kelas_mhs).sort_values("f1", ascending=False)

def bobot_akhir():
    global data_olah, nilai_baru, nilai_proses
    print("Banyak titik:", len(fitur_mhs))
    print("Bentuk data latih/uji:", berkas_temp.shape, tabel_baru.shape)
    print(berkas_akhir.round(4).to_string(index=False))
    nilai_proses = str(berkas_akhir.iloc[0]["kernel"])
    print("Kernel dengan F1 tertinggi:", nilai_proses)
    for nilai_baru, data_olah in angka_final.items():
        print(f"{nilai_baru}: support vector per kelas = {data_olah.n_support_.tolist()}")
    print("Rata-rata fitur setelah scaling:", np.round(berkas_temp.mean(axis=0), 5))
    print("Simpangan baku fitur setelah scaling:", np.round(berkas_temp.std(axis=0), 4))
    print("Jumlah support vector paling sedikit:", int(berkas_akhir["support_vector"].min()))
    assert {"linear", "rbf", "poly"} == set(berkas_akhir["kernel"])
    assert np.isfinite(berkas_akhir.select_dtypes("number")).all().all()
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


# simpan hasil sementara
bobot_akhir()

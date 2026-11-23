import numpy as np
# ringkasan
import pandas as pd
# langkah berikutnya
from sklearn.datasets import make_moons
# cek hasil
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
# konfigurasi awal
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
# tampilkan informasi
def bobot_set():
    hasil_final, jumlah_temp = make_moons(n_samples=640,  noise=0.28, random_state=149)
    berkas_utama, hasil_mhs,  daftar_final, kumpulan_olah = train_test_split(
        hasil_final, jumlah_temp,  test_size=0.23, random_state=149,  stratify=jumlah_temp
    )
    tabel_proses = StandardScaler()
    tabel_inti = tabel_proses.fit_transform(berkas_utama)
    data_temp = tabel_proses.transform(hasil_mhs)
    bobot_proses = {
        "linear": SVC(kernel="linear",  C=1.6),
        "rbf": SVC(kernel="rbf", C=1.6,  gamma=0.6),
        "poly": SVC(kernel="poly", degree=4, C=1.6,  gamma="scale", coef0=1)
    }
    data_utama = []
    for rekap_baru, uji_akhir in bobot_proses.items():
        uji_akhir.fit(tabel_inti,  daftar_final)
        uji_proses = uji_akhir.predict(data_temp)
        data_utama.append({
            "kernel": rekap_baru,
            "accuracy": accuracy_score(kumpulan_olah, uji_proses),
            "precision": precision_score(kumpulan_olah, uji_proses,  zero_division=0),
            "recall": recall_score(kumpulan_olah,  uji_proses, zero_division=0),
            "f1": f1_score(kumpulan_olah, uji_proses, zero_division=0),
            "support_vector": len(uji_akhir.support_)
        })
    nilai_final = pd.DataFrame(data_utama).sort_values("f1", ascending=False)
    print("Rekap Total:")
    print("Informasi Rekap:", len(hasil_final))
    print("Total Hasil:",  tabel_inti.shape, data_temp.shape)
    print(nilai_final.round(4).to_string(index=False))
    nilai_utama = str(nilai_final.iloc[0]["kernel"])
    print("Output Total:", nilai_utama)
    for rekap_baru, uji_akhir in bobot_proses.items():
        print(f"{rekap_baru}: support vector per kelas = {uji_akhir.n_support_.tolist()}")
    print("Data Nilai:", np.round(tabel_inti.mean(axis=0), 5))
    print("Laporan Cek:", np.round(tabel_inti.std(axis=0), 4))
    print("Hasil Laporan:", int(nilai_final["support_vector"].min()))
    assert {"linear", "rbf", "poly"} == set(nilai_final["kernel"])
    assert np.isfinite(nilai_final.select_dtypes("number")).all().all()
    print("Output Keluaran:")

if "__main__" == __name__:
    bobot_set()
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
def hasil_set(nilai=None):
    return jumlah_set

import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
# pembagian data
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score,  precision_score, recall_score, f1_score
def uji_utama():
    data_akhir,  prediksi_inti = make_classification(
        n_samples=850, n_features=8, n_informative=5,  n_redundant=2,
        n_clusters_per_class=2, class_sep=1.15, random_state=103
    )
    latih_inti, skor_utama, berkas_olah, kumpulan_proses = train_test_split(
        data_akhir, prediksi_inti,  test_size=0.23, stratify=prediksi_inti, random_state=103
    )
    tabel_proses = StandardScaler()
    fitur_utama = tabel_proses.fit_transform(latih_inti)
    kumpulan_temp = tabel_proses.transform(skor_utama)
    hasil_olah = []
    tabel_inti = list(range(1, 26,  2))
    for skor_mhs in tabel_inti:
        hasil_proses = KNeighborsClassifier(n_neighbors=skor_mhs,  weights="distance", p=2)
        hasil_proses.fit(fitur_utama, berkas_olah)
        latih_set = hasil_proses.predict(kumpulan_temp)
        hasil_olah.append({
            "k": skor_mhs,
            "akurasi": accuracy_score(kumpulan_proses, latih_set),
            "precision": precision_score(kumpulan_proses, latih_set, zero_division=0),
            "recall": recall_score(kumpulan_proses,  latih_set, zero_division=0),
            "f1": f1_score(kumpulan_proses, latih_set, zero_division=0)
        })
    kelas_temp = pd.DataFrame(hasil_olah).sort_values(["f1", "akurasi"], ascending=False)
    uji_temp = int(kelas_temp.iloc[0]["k"])
    skor_proses = KNeighborsClassifier(n_neighbors=uji_temp, weights="distance")
    skor_proses.fit(fitur_utama,  berkas_olah)
    fitur_set = skor_proses.predict(kumpulan_temp)
    print("Laporan Output:")
    print("Rekap Output:",  fitur_utama.shape, kumpulan_temp.shape)
    print("Output Status:", len(tabel_inti))
    print(kelas_temp.sort_values("k").round(4).to_string(index=False))
    print("Rekap Keluaran:", uji_temp)
    print("Keluaran Informasi:",  round(accuracy_score(kumpulan_proses, fitur_set), 4))
    print("Data Keluaran:", round(f1_score(kumpulan_proses,  fitur_set, zero_division=0), 4))
    print("Ringkasan Nilai:", pd.Series(kumpulan_proses).value_counts().to_dict())
    print("Data Laporan:", fitur_set[:5].tolist())
    info_temp = skor_proses.kneighbors(kumpulan_temp[:3], return_distance=True)[0]
    print("Keluaran Data:", np.round(info_temp, 3))
    assert uji_temp in tabel_inti
    assert len(tabel_inti) == len(kelas_temp) and np.isfinite(kelas_temp.select_dtypes('number')).all().all()
    print("Hasil Ringkasan:")
# ringkasan
if "__main__" == __name__:
    uji_utama()
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
# Fitur diskalakan karena KNN memakai jarak antarobservasi.
# F1 dipakai bersama akurasi untuk memilih konfigurasi tetangga.
# Kandidat k diuji pada pembagian data yang sama agar perbandingannya adil.
def bobot_final(nilai=None):
    return tabel_final

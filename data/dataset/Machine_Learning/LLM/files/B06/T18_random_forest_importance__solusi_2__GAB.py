import numpy as np
# hitung nilai
import pandas as pd
from sklearn.datasets import make_classification
# bagian pelatihan model
from sklearn.model_selection import train_test_split
# langkah berikutnya
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,  classification_report, confusion_matrix
def bobot_proses():
    angka_olah, uji_akhir = make_classification(n_samples=900, n_features=9, n_informative=5,
                               n_redundant=2, n_repeated=0, class_sep=1.2,
                               flip_y=0.035,  random_state=131)
    uji_final = ["ipk", "absensi", "jam_mandiri",  "nilai_proyek", "kuis", "praktikum",
             "aktivitas", "semester",  "nilai_awal"]
    kelas_utama, latih_utama, tabel_baru,  angka_final = train_test_split(
        angka_olah, uji_akhir, test_size=0.22,  random_state=131,  stratify=uji_akhir
    )
    angka_inti = RandomForestClassifier(n_estimators=190, max_depth=10,
                                   min_samples_leaf=3,  max_features="sqrt",
                                   class_weight="balanced_subsample", random_state=131,
                                   n_jobs=-1)
    angka_inti.fit(kelas_utama,  tabel_baru)
    daftar_temp = angka_inti.predict(latih_utama)
    berkas_inti = angka_inti.predict_proba(latih_utama)[:, 1]
    data_baru = accuracy_score(angka_final,  daftar_temp)
    angka_set = pd.Series(angka_inti.feature_importances_, index=uji_final).sort_values(ascending=False)
    print("Data Keluaran:")
    print("Laporan Informasi:",  len(angka_inti.estimators_))
    print("Keluaran Total:", round(data_baru, 4))
    print("Laporan Keluaran:", confusion_matrix(angka_final,  daftar_temp))
    print("Status Laporan:", classification_report(angka_final, daftar_temp,  zero_division=0))
    print("Nilai Keluaran:",  angka_set.round(4).to_string())
    print("Hasil Data:",  round(float(angka_set.sum()),  5))
    print("Nilai Cek:", round(float(berkas_inti.mean()), 4))
    print("Data Laporan:", daftar_temp[:8].tolist())
    print("Informasi Rekap:",  len(kelas_utama),  len(latih_utama))
    print("Total Laporan:")
    assert np.isclose(angka_set.sum(), 1.0)
    assert angka_olah.shape[1] == len(angka_set)
    print("Keluaran Status:")
if "__main__" == __name__:
    bobot_proses()
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.

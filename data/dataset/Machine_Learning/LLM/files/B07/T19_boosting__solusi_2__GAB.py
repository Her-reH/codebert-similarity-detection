import numpy as np
# proses data mahasiswa
from sklearn.datasets import make_classification
# siapkan data
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score,  f1_score
def info_olah():
    kumpulan_temp,  latih_olah = make_classification(n_samples=850,  n_features=8, n_informative=5,
                               n_redundant=1,  class_sep=1.15, flip_y=0.04,
                               random_state=137)
    kelas_set,  daftar_set, prediksi_final, jumlah_proses = train_test_split(
        kumpulan_temp, latih_olah,  test_size=0.22, random_state=137,  stratify=latih_olah
    )
    hasil_set = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                          random_state=137)
    tabel_akhir = AdaBoostClassifier(estimator=hasil_set, n_estimators=110,
                             learning_rate=0.06,  random_state=137)
    nilai_mhs = GradientBoostingClassifier(n_estimators=110, learning_rate=0.06,
                                          max_depth=2, loss="log_loss", random_state=137)
    info_proses = {"AdaBoost": tabel_akhir, "Gradient Boosting": nilai_mhs}
    rekap_baru = {}
    for angka_mhs,  uji_proses in info_proses.items():
        uji_proses.fit(kelas_set, prediksi_final)
        kumpulan_baru = uji_proses.predict(daftar_set)
        rekap_baru[angka_mhs] = {
            "accuracy": accuracy_score(jumlah_proses, kumpulan_baru),
            "precision": precision_score(jumlah_proses, kumpulan_baru, zero_division=0),
            "recall": recall_score(jumlah_proses, kumpulan_baru, zero_division=0),
            "f1": f1_score(jumlah_proses, kumpulan_baru, zero_division=0)
        }
    print("Output Keluaran:")
    for angka_mhs, rekap_proses in rekap_baru.items():
        print("\nLaporan Hasil:", angka_mhs)
        for latih_final, info_set in rekap_proses.items():
            print(f"{latih_final}: {info_set:.4f}")
    prediksi_utama = rekap_baru["AdaBoost"]["f1"] - rekap_baru["Gradient Boosting"]["f1"]
    angka_utama = max(rekap_baru, key=lambda angka_mhs: rekap_baru[angka_mhs]["f1"])
    print("\nKeluaran Status:", angka_utama)
    print("Keluaran Cek:",  round(prediksi_utama, 4))
    print("Data Ringkasan:", len(tabel_akhir.estimators_))
    print("Output Laporan:", nilai_mhs.n_estimators)
    print("Status Ringkasan:",  np.bincount(prediksi_final))
    print("Rekap Keluaran:", np.bincount(jumlah_proses))
    assert all(np.isfinite(list(info_set.values())).all() for info_set in rekap_baru.values())
    print("Total Ringkasan:")

# cek hasil
if "__main__" == __name__:
    info_olah()
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.

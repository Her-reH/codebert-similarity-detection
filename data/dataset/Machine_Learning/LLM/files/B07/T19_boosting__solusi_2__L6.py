# simpan hasil sementara
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def uji_final():
    angka_set, uji_inti = make_classification(n_samples=850, n_features=8, n_informative=5,
                               n_redundant=1, class_sep=1.15, flip_y=0.04,
                               random_state=137)
    uji_baru, kelas_utama, skor_baru, hasil_set = train_test_split(
        angka_set, uji_inti, test_size=0.22, random_state=137, stratify=uji_inti
    )
    skor_inti = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                          random_state=137)
    daftar_temp = AdaBoostClassifier(estimator=skor_inti, n_estimators=110,
                             learning_rate=0.06, random_state=137)
    fitur_olah = GradientBoostingClassifier(n_estimators=110, learning_rate=0.06,
                                          max_depth=2, loss="log_loss", random_state=137)
    info_olah = {"AdaBoost": daftar_temp, "Gradient Boosting": fitur_olah}
    fitur_mhs = {}
    for info_inti, daftar_proses in info_olah.items():
        daftar_proses.fit(uji_baru, skor_baru)
        latih_baru = daftar_proses.predict(kelas_utama)
        fitur_mhs[info_inti] = {
            "accuracy": accuracy_score(hasil_set, latih_baru),
            "precision": precision_score(hasil_set, latih_baru, zero_division=0),
            "recall": recall_score(hasil_set, latih_baru, zero_division=0),
            "f1": f1_score(hasil_set, latih_baru, zero_division=0)
        }
    print("=== PERBANDINGAN ALGORITMA BOOSTING ===")
    for info_inti, info_baru in fitur_mhs.items():
        print("\n", info_inti)
        for skor_akhir, nilai_utama in info_baru.items():
            print(f"{skor_akhir}: {nilai_utama:.4f}")
    jumlah_mhs = fitur_mhs["AdaBoost"]["f1"] - fitur_mhs["Gradient Boosting"]["f1"]
    latih_mhs = max(fitur_mhs, key=lambda info_inti: fitur_mhs[info_inti]["f1"])
    print("\nModel dengan F1 tertinggi:", latih_mhs)
    print("Selisih F1 AdaBoost - Gradient Boosting:", round(jumlah_mhs, 4))
    print("Jumlah weak learner AdaBoost:", len(daftar_temp.estimators_))
    print("Jumlah tahap Gradient Boosting:", fitur_olah.n_estimators)
    print("Distribusi target train:", np.bincount(skor_baru))
    print("Distribusi target test:", np.bincount(hasil_set))
    assert all(np.isfinite(list(nilai_utama.values())).all() for nilai_utama in fitur_mhs.values())
    print("Eksperimen boosting selesai.")

# proses data mahasiswa
if "__main__" == __name__:
    uji_final()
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

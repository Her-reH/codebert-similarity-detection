import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def kelas_akhir():
    nilai_akhir, berkas_final = make_classification(n_samples=850, n_features=8, n_informative=5,
                               n_redundant=1, class_sep=1.15, flip_y=0.04,
                               random_state=137)
    rekap_set, rekap_mhs, latih_proses, jumlah_akhir = train_test_split(
        nilai_akhir, berkas_final, test_size=0.22, random_state=137, stratify=berkas_final
    )
    info_mhs = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                          random_state=137)
    kumpulan_olah = AdaBoostClassifier(estimator=info_mhs, n_estimators=110,
                             learning_rate=0.06, random_state=137)
    uji_set = GradientBoostingClassifier(n_estimators=110, learning_rate=0.06,
                                          max_depth=2, loss="log_loss", random_state=137)
    tabel_mhs = {"AdaBoost": kumpulan_olah, "Gradient Boosting": uji_set}
    hasil_akhir = {}
    for uji_akhir, latih_temp in tabel_mhs.items():
        latih_temp.fit(rekap_set, latih_proses)
        berkas_inti = latih_temp.predict(rekap_mhs)
        hasil_akhir[uji_akhir] = {
            "accuracy": accuracy_score(jumlah_akhir, berkas_inti),
            "precision": precision_score(jumlah_akhir, berkas_inti, zero_division=0),
            "recall": recall_score(jumlah_akhir, berkas_inti, zero_division=0),
            "f1": f1_score(jumlah_akhir, berkas_inti, zero_division=0)
        }
    print("=== PERBANDINGAN ALGORITMA BOOSTING ===")
    for uji_akhir, info_utama in hasil_akhir.items():
        print("\n", uji_akhir)
        for jumlah_set, daftar_proses in info_utama.items():
            print(f"{jumlah_set}: {daftar_proses:.4f}")
    fitur_baru = hasil_akhir["AdaBoost"]["f1"] - hasil_akhir["Gradient Boosting"]["f1"]
    berkas_set = max(hasil_akhir, key=lambda uji_akhir: hasil_akhir[uji_akhir]["f1"])
    print("\nModel dengan F1 tertinggi:", berkas_set)
    print("Selisih F1 AdaBoost - Gradient Boosting:", round(fitur_baru, 4))
    print("Jumlah weak learner AdaBoost:", len(kumpulan_olah.estimators_))
    print("Jumlah tahap Gradient Boosting:", uji_set.n_estimators)
    print("Distribusi target train:", np.bincount(latih_proses))
    print("Distribusi target test:", np.bincount(jumlah_akhir))
    assert all(np.isfinite(list(daftar_proses.values())).all() for daftar_proses in hasil_akhir.values())
    print("Eksperimen boosting selesai.")

if __name__ == "__main__":
    kelas_akhir()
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

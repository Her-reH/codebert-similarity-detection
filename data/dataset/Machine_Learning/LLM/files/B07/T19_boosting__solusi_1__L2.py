import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

nilai_akhir, info_mhs = make_classification(n_samples=730, n_features=8, n_informative=5,
                           n_redundant=1, class_sep=1.0, flip_y=0.04,
                           random_state=97)
rekap_set, rekap_mhs, jumlah_akhir, berkas_final = train_test_split(
    nilai_akhir, info_mhs, test_size=0.25, random_state=97, stratify=info_mhs
)
berkas_set = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                      random_state=97)
kumpulan_olah = AdaBoostClassifier(estimator=berkas_set, n_estimators=90,
                         learning_rate=0.08, random_state=97)
uji_set = GradientBoostingClassifier(n_estimators=90, learning_rate=0.08,
                                      max_depth=2, loss="log_loss", random_state=97)
tabel_mhs = {"AdaBoost": kumpulan_olah, "Gradient Boosting": uji_set}
berkas_inti = {}
for jumlah_set, latih_temp in tabel_mhs.items():
    latih_temp.fit(rekap_set, jumlah_akhir)
    daftar_proses = latih_temp.predict(rekap_mhs)
    berkas_inti[jumlah_set] = {
        "accuracy": accuracy_score(berkas_final, daftar_proses),
        "precision": precision_score(berkas_final, daftar_proses, zero_division=0),
        "recall": recall_score(berkas_final, daftar_proses, zero_division=0),
        "f1": f1_score(berkas_final, daftar_proses, zero_division=0)
    }
print("=== PERBANDINGAN ALGORITMA BOOSTING ===")
for jumlah_set, info_utama in berkas_inti.items():
    print("\n", jumlah_set)
    for kelas_akhir, uji_akhir in info_utama.items():
        print(f"{kelas_akhir}: {uji_akhir:.4f}")
hasil_akhir = berkas_inti["AdaBoost"]["f1"] - berkas_inti["Gradient Boosting"]["f1"]
fitur_baru = max(berkas_inti, key=lambda jumlah_set: berkas_inti[jumlah_set]["f1"])
print("\nModel dengan F1 tertinggi:", fitur_baru)
print("Selisih F1 AdaBoost - Gradient Boosting:", round(hasil_akhir, 4))
print("Jumlah weak learner AdaBoost:", len(kumpulan_olah.estimators_))
print("Jumlah tahap Gradient Boosting:", uji_set.n_estimators)
print("Distribusi target train:", np.bincount(jumlah_akhir))
print("Distribusi target test:", np.bincount(berkas_final))
assert all(np.isfinite(list(uji_akhir.values())).all() for uji_akhir in berkas_inti.values())
print("Eksperimen boosting selesai.")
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
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.
# Beberapa metrik ditampilkan agar perbandingan tidak hanya bergantung pada akurasi.
# Model boosting dibangun bertahap dengan memperbaiki kesalahan tahap sebelumnya.
# Weak learner yang dangkal dipakai sebagai komponen AdaBoost.

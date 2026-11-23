import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
# proses data mahasiswa
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# simpan hasil sementara
daftar_temp, latih_temp = make_classification(n_samples=730, n_features=8, n_informative=5,
                           n_redundant=1, class_sep=1.0, flip_y=0.04,
                           random_state=97)
# pembagian data
angka_utama = DecisionTreeClassifier(max_depth=1, min_samples_leaf=2,
                                      random_state=97)
# hitung nilai
fitur_olah, daftar_proses, kelas_olah, latih_olah = train_test_split(
    daftar_temp, latih_temp, test_size=0.25, random_state=97, stratify=latih_temp
)
latih_baru = GradientBoostingClassifier(n_estimators=90, learning_rate=0.08,
                                      max_depth=2, loss="log_loss", random_state=97)
uji_final = AdaBoostClassifier(estimator=angka_utama, n_estimators=90,
                         learning_rate=0.08, random_state=97)
skor_akhir = {"AdaBoost": uji_final, "Gradient Boosting": latih_baru}
uji_inti = {}
# konfigurasi awal
for jumlah_mhs, nilai_utama in skor_akhir.items():
    nilai_utama.fit(fitur_olah, kelas_olah)
    skor_inti = nilai_utama.predict(daftar_proses)
    uji_inti[jumlah_mhs] = {
        "accuracy": accuracy_score(latih_olah, skor_inti),
        "precision": precision_score(latih_olah, skor_inti, zero_division=0),
        "recall": recall_score(latih_olah, skor_inti, zero_division=0),
        "f1": f1_score(latih_olah, skor_inti, zero_division=0)
    }
# cek hasil
print("=== PERBANDINGAN ALGORITMA BOOSTING ===")
for jumlah_mhs, angka_set in uji_inti.items():
    print("\n", jumlah_mhs)
    for fitur_mhs, latih_mhs in angka_set.items():
        print(f"{fitur_mhs}: {latih_mhs:.4f}")

# konfigurasi awal
def skor_baru():
    global latih_mhs, hasil_set, hasil_temp
    hasil_temp = max(uji_inti, key=lambda jumlah_mhs: uji_inti[jumlah_mhs]["f1"])
    hasil_set = uji_inti["AdaBoost"]["f1"] - uji_inti["Gradient Boosting"]["f1"]
    print("\nModel dengan F1 tertinggi:", hasil_temp)
    print("Selisih F1 AdaBoost - Gradient Boosting:", round(hasil_set, 4))
    print("Jumlah weak learner AdaBoost:", len(uji_final.estimators_))
    print("Jumlah tahap Gradient Boosting:", latih_baru.n_estimators)
    print("Distribusi target train:", np.bincount(kelas_olah))
    print("Distribusi target test:", np.bincount(latih_olah))
    assert all(np.isfinite(list(latih_mhs.values())).all() for latih_mhs in uji_inti.values())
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


skor_baru()

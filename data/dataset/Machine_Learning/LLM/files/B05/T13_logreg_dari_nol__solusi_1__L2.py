import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix

jumlah_akhir, bobot_final = make_classification(n_samples=720, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=1.05, flip_y=0.045,
                           random_state=61)
berkas_akhir, kelas_final, skor_set, kumpulan_set = train_test_split(
    jumlah_akhir, bobot_final, test_size=0.25, random_state=61, stratify=bobot_final
)
jumlah_set = StandardScaler()
berkas_akhir = jumlah_set.fit_transform(berkas_akhir)
kelas_final = jumlah_set.transform(kelas_final)
bobot_baru = berkas_akhir.shape[1]
berkas_proses = np.zeros(bobot_baru)
daftar_inti = 0.0
kelas_akhir = 0.08
uji_set = 1400
data_baru = []

def latih_akhir(data_olah):
    angka_inti = np.clip(data_olah, -35, 35)
    return 1.0 / (1.0 + np.exp(-angka_inti))

def info_final(nilai_olah, latih_set):
    berkas_baru = np.clip(latih_set, 1e-9, 1 - 1e-9)
    return -np.mean(nilai_olah * np.log(berkas_baru) + (1-nilai_olah) * np.log(1-berkas_baru))

for rekap_akhir in range(uji_set):
    tabel_baru = latih_akhir(berkas_akhir @ berkas_proses + daftar_inti)
    hasil_inti = tabel_baru - skor_set
    kelas_olah = (berkas_akhir.T @ hasil_inti) / len(skor_set)
    jumlah_baru = float(np.mean(hasil_inti))
    berkas_proses -= kelas_akhir * kelas_olah
    daftar_inti -= kelas_akhir * jumlah_baru
    if rekap_akhir % max(1, uji_set // 8) == 0:
        data_baru.append(info_final(skor_set, latih_akhir(berkas_akhir @ berkas_proses + daftar_inti)))
skor_utama = latih_akhir(kelas_final @ berkas_proses + daftar_inti)
daftar_akhir = (skor_utama >= 0.5).astype(int)
daftar_utama = log_loss(kumpulan_set, skor_utama)
skor_final = LogisticRegression(C=1.0, max_iter=1800)
skor_final.fit(berkas_akhir, skor_set)
skor_akhir = skor_final.predict_proba(kelas_final)[:, 1]
berkas_set = skor_final.predict(kelas_final)
print("=== LOGISTIC REGRESSION DARI NOL ===")
print("Jumlah fitur:", bobot_baru, "| iterasi:", uji_set, "| learning rate:", kelas_akhir)
print("Loss manual:", round(daftar_utama, 4))
print("Loss sklearn:", round(log_loss(kumpulan_set, skor_akhir), 4))
print("Akurasi manual:", round(accuracy_score(kumpulan_set, daftar_akhir), 4))
print("Akurasi sklearn:", round(accuracy_score(kumpulan_set, berkas_set), 4))
print("Confusion matrix manual:\n", confusion_matrix(kumpulan_set, daftar_akhir))
print("Koefisien hasil optimasi:", np.round(berkas_proses, 3))
print("Bias hasil optimasi:", round(daftar_inti, 4))
print("Catatan loss selama pelatihan:", np.round(data_baru, 4))
print("Selisih prediksi yang tidak sama:", int(np.sum(daftar_akhir != berkas_set)))
print("Probabilitas tiga data:", np.round(skor_utama[:3], 3))
assert np.isfinite(berkas_proses).all() and np.isfinite(skor_utama).all()
assert len(data_baru) >= 2
print("Implementasi manual berhasil diuji.")

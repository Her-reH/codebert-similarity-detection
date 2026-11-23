import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

berkas_inti, angka_set = make_moons(n_samples=480, noise=0.22, random_state=341)
data_temp, angka_utama, kelas_akhir, jumlah_baru = train_test_split(
    berkas_inti, angka_set, test_size=0.25, random_state=341, stratify=angka_set
)
skor_baru = [1, 2, 3, 5, 8, None]
tabel_olah = []
for fitur_final in skor_baru:
    skor_akhir = DecisionTreeClassifier(max_depth=fitur_final, min_samples_leaf=2,
                                   random_state=341)
    skor_akhir.fit(data_temp, kelas_akhir)
    latih_mhs = accuracy_score(kelas_akhir, skor_akhir.predict(data_temp))
    nilai_temp = accuracy_score(jumlah_baru, skor_akhir.predict(angka_utama))
    tabel_olah.append({"depth": str(fitur_final), "train": latih_mhs,
                    "test": nilai_temp, "gap": latih_mhs - nilai_temp})
kelas_utama = pd.DataFrame(tabel_olah)
berkas_olah = DecisionTreeClassifier(max_depth=5, min_samples_leaf=2,
                                      random_state=341)
data_olah, latih_akhir, nilai_akhir = learning_curve(
    berkas_olah, data_temp, kelas_akhir,
    train_sizes=np.linspace(0.25, 1.0, 4), cv=StratifiedKFold(4, shuffle=True, random_state=341),
    scoring="accuracy", n_jobs=1
)
print("=== OBSERVASI UNDERFITTING DAN OVERFITTING ===")
print("Jumlah data:", len(berkas_inti), "| noise:", 0.22)
print("Skor berdasarkan kedalaman pohon:\n", kelas_utama.round(4).to_string(index=False))
daftar_proses = kelas_utama.sort_values("gap", ascending=False).iloc[0]
print("Gap train-test terbesar pada depth:", daftar_proses["depth"], "sebesar", round(float(daftar_proses["gap"]), 4))
print("Jumlah training sample pada learning curve:", data_olah.tolist())
for uji_final, tabel_proses in enumerate(data_olah):
    print(f"Sampel={tabel_proses}: train={latih_akhir[:, uji_final].mean():.3f}, validasi={nilai_akhir[:, uji_final].mean():.3f}")
latih_temp = int(np.argmax(nilai_akhir.mean(axis=0)))
print("Ukuran data dengan rerata validasi terbaik:", int(data_olah[latih_temp]))
print("Skor validasi terbaik:", round(float(nilai_akhir.mean(axis=0)[latih_temp]), 4))
assert len(kelas_utama) == len(skor_baru)
assert np.isfinite(kelas_utama[["train", "test", "gap"]].to_numpy()).all()
print("Eksperimen kurva pembelajaran selesai.")
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.
# Skor train dan test dibaca bersamaan untuk melihat jarak generalisasi.
# Learning curve merangkum skor pada beberapa ukuran sampel pelatihan.
# Kedalaman pohon mengubah kapasitas model dan risiko memorisasi.

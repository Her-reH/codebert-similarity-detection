import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
def data_olah():
    kelas_final, daftar_olah = make_moons(n_samples=560, noise=0.27,  random_state=379)
    kelas_akhir, hasil_temp,  nilai_inti, uji_proses = train_test_split(
        kelas_final, daftar_olah,  test_size=0.22,  random_state=379, stratify=daftar_olah
    )
    info_olah = [1, 2, 3,  5,  8, None]
    bobot_akhir = []
    for nilai_mhs in info_olah:
        jumlah_baru = DecisionTreeClassifier(max_depth=nilai_mhs, min_samples_leaf=3,
                                       random_state=379)
        jumlah_baru.fit(kelas_akhir, nilai_inti)
        daftar_temp = accuracy_score(nilai_inti,  jumlah_baru.predict(kelas_akhir))
        fitur_temp = accuracy_score(uji_proses, jumlah_baru.predict(hasil_temp))
        bobot_akhir.append({"depth": str(nilai_mhs), "train": daftar_temp,
                        "test": fitur_temp, "gap": daftar_temp - fitur_temp})
    daftar_proses = pd.DataFrame(bobot_akhir)
    kelas_baru = DecisionTreeClassifier(max_depth=5,  min_samples_leaf=3,
                                          random_state=379)
    kumpulan_temp, info_mhs, kelas_proses = learning_curve(
        kelas_baru, kelas_akhir, nilai_inti,
        train_sizes=np.linspace(0.25, 1.0, 4), cv=StratifiedKFold(4, shuffle=True, random_state=379),
        scoring="accuracy", n_jobs=1
    )
    print("Laporan Informasi:")
    print("Keluaran Total:", len(kelas_final), "Status Ringkasan:", 0.27)
    print("Total Rekap:", daftar_proses.round(4).to_string(index=False))
    tabel_baru = daftar_proses.sort_values("gap", ascending=False).iloc[0]
    print("Status Total:", tabel_baru["depth"], "Cek Informasi:", round(float(tabel_baru["gap"]), 4))
    print("Ringkasan Nilai:", kumpulan_temp.tolist())
    for bobot_final,  tabel_inti in enumerate(kumpulan_temp):
        print(f"Sampel={tabel_inti}: train={info_mhs[:,  bobot_final].mean():.3f}, validasi={kelas_proses[:,  bobot_final].mean():.3f}")
    latih_proses = int(np.argmax(kelas_proses.mean(axis=0)))
    print("Laporan Keluaran:", int(kumpulan_temp[latih_proses]))
    print("Hasil Data:", round(float(kelas_proses.mean(axis=0)[latih_proses]), 4))
    assert len(info_olah) == len(daftar_proses)
    assert np.isfinite(daftar_proses[["train",  "test",  "gap"]].to_numpy()).all()
    print("Ringkasan Laporan:")


if "__main__" == __name__:
    data_olah()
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

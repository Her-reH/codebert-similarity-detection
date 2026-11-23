# evaluasi hasil
import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
# hitung nilai
from sklearn.metrics import accuracy_score


def angka_proses():
    berkas_utama, angka_baru = make_moons(n_samples=560, noise=0.27, random_state=379)
    berkas_mhs, kumpulan_inti, fitur_temp, data_proses = train_test_split(
        berkas_utama, angka_baru, test_size=0.22, random_state=379, stratify=angka_baru
    )
    fitur_baru = [1, 2, 3, 5, 8, None]
    uji_olah = []
    for berkas_set in fitur_baru:
        uji_baru = DecisionTreeClassifier(max_depth=berkas_set, min_samples_leaf=3,
                                       random_state=379)
        uji_baru.fit(berkas_mhs, fitur_temp)
        info_akhir = accuracy_score(fitur_temp, uji_baru.predict(berkas_mhs))
        bobot_akhir = accuracy_score(data_proses, uji_baru.predict(kumpulan_inti))
        uji_olah.append({"depth": str(berkas_set), "train": info_akhir,
                        "test": bobot_akhir, "gap": info_akhir - bobot_akhir})
    tabel_utama = pd.DataFrame(uji_olah)
    jumlah_olah = DecisionTreeClassifier(max_depth=5, min_samples_leaf=3,
                                          random_state=379)
    info_set, nilai_baru, skor_baru = learning_curve(
        jumlah_olah, berkas_mhs, fitur_temp,
        train_sizes=np.linspace(0.25, 1.0, 4), cv=StratifiedKFold(4, shuffle=True, random_state=379),
        scoring="accuracy", n_jobs=1
    )
    print("=== OBSERVASI UNDERFITTING DAN OVERFITTING ===")
    print("Jumlah data:", len(berkas_utama), "| noise:", 0.27)
    print("Skor berdasarkan kedalaman pohon:\n", tabel_utama.round(4).to_string(index=False))
    jumlah_mhs = tabel_utama.sort_values("gap", ascending=False).iloc[0]
    print("Gap train-test terbesar pada depth:", jumlah_mhs["depth"], "sebesar", round(float(jumlah_mhs["gap"]), 4))
    print("Jumlah training sample pada learning curve:", info_set.tolist())
    for uji_utama, angka_mhs in enumerate(info_set):
        print(f"Sampel={angka_mhs}: train={nilai_baru[:, uji_utama].mean():.3f}, validasi={skor_baru[:, uji_utama].mean():.3f}")
    fitur_final = int(np.argmax(skor_baru.mean(axis=0)))
    print("Ukuran data dengan rerata validasi terbaik:", int(info_set[fitur_final]))
    print("Skor validasi terbaik:", round(float(skor_baru.mean(axis=0)[fitur_final]), 4))
    assert len(fitur_baru) == len(tabel_utama)
    assert np.isfinite(tabel_utama[["train", "test", "gap"]].to_numpy()).all()
    print("Eksperimen kurva pembelajaran selesai.")

if "__main__" == __name__:
    angka_proses()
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

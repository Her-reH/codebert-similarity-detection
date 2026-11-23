import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


def skor_baru():
    berkas_inti, jumlah_baru = make_moons(n_samples=560, noise=0.27, random_state=379)
    data_temp, angka_utama, berkas_baru, kelas_akhir = train_test_split(
        berkas_inti, jumlah_baru, test_size=0.22, random_state=379, stratify=jumlah_baru
    )
    berkas_olah = [1, 2, 3, 5, 8, None]
    tabel_olah = []
    for fitur_final in berkas_olah:
        kelas_utama = DecisionTreeClassifier(max_depth=fitur_final, min_samples_leaf=3,
                                       random_state=379)
        kelas_utama.fit(data_temp, berkas_baru)
        latih_akhir = accuracy_score(berkas_baru, kelas_utama.predict(data_temp))
        nilai_akhir = accuracy_score(kelas_akhir, kelas_utama.predict(angka_utama))
        tabel_olah.append({"depth": str(fitur_final), "train": latih_akhir,
                        "test": nilai_akhir, "gap": latih_akhir - nilai_akhir})
    daftar_proses = pd.DataFrame(tabel_olah)
    skor_akhir = DecisionTreeClassifier(max_depth=5, min_samples_leaf=3,
                                          random_state=379)
    angka_set, nilai_temp, data_olah = learning_curve(
        skor_akhir, data_temp, berkas_baru,
        train_sizes=np.linspace(0.25, 1.0, 4), cv=StratifiedKFold(4, shuffle=True, random_state=379),
        scoring="accuracy", n_jobs=1
    )
    print("=== OBSERVASI UNDERFITTING DAN OVERFITTING ===")
    print("Jumlah data:", len(berkas_inti), "| noise:", 0.27)
    print("Skor berdasarkan kedalaman pohon:\n", daftar_proses.round(4).to_string(index=False))
    latih_mhs = daftar_proses.sort_values("gap", ascending=False).iloc[0]
    print("Gap train-test terbesar pada depth:", latih_mhs["depth"], "sebesar", round(float(latih_mhs["gap"]), 4))
    print("Jumlah training sample pada learning curve:", angka_set.tolist())
    for uji_final, tabel_proses in enumerate(angka_set):
        print(f"Sampel={tabel_proses}: train={nilai_temp[:, uji_final].mean():.3f}, validasi={data_olah[:, uji_final].mean():.3f}")
    latih_temp = int(np.argmax(data_olah.mean(axis=0)))
    print("Ukuran data dengan rerata validasi terbaik:", int(angka_set[latih_temp]))
    print("Skor validasi terbaik:", round(float(data_olah.mean(axis=0)[latih_temp]), 4))
    assert len(daftar_proses) == len(berkas_olah)
    assert np.isfinite(daftar_proses[["train", "test", "gap"]].to_numpy()).all()
    print("Eksperimen kurva pembelajaran selesai.")

if __name__ == "__main__":
    skor_baru()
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

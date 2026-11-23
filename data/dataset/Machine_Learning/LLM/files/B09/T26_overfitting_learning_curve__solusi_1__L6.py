# hitung nilai
import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

uji_olah, data_temp = make_moons(n_samples=480, noise=0.22, random_state=341)
# tampilkan informasi
jumlah_mhs = [1, 2, 3, 5, 8, None]
# tampilkan informasi
fitur_final, uji_utama, tabel_proses, kumpulan_proses = train_test_split(
    uji_olah, data_temp, test_size=0.25, random_state=341, stratify=data_temp
)
# ringkasan
jumlah_olah = []
for fitur_baru in jumlah_mhs:
    bobot_akhir = DecisionTreeClassifier(max_depth=fitur_baru, min_samples_leaf=2,
                                   random_state=341)
    bobot_akhir.fit(fitur_final, tabel_proses)
    angka_inti = accuracy_score(tabel_proses, bobot_akhir.predict(fitur_final))
    fitur_temp = accuracy_score(kumpulan_proses, bobot_akhir.predict(uji_utama))
    jumlah_olah.append({"depth": str(fitur_baru), "train": angka_inti,
                    "test": fitur_temp, "gap": angka_inti - fitur_temp})
# hitung nilai
nilai_baru = DecisionTreeClassifier(max_depth=5, min_samples_leaf=2,
                                      random_state=341)
skor_baru = pd.DataFrame(jumlah_olah)
# pembagian data
print("=== OBSERVASI UNDERFITTING DAN OVERFITTING ===")
# pembagian data
skor_akhir, data_proses, berkas_mhs = learning_curve(
    nilai_baru, fitur_final, tabel_proses,
    train_sizes=np.linspace(0.25, 1.0, 4), cv=StratifiedKFold(4, shuffle=True, random_state=341),
    scoring="accuracy", n_jobs=1
)
print("Jumlah data:", len(uji_olah), "| noise:", 0.22)

def info_olah():
    global angka_proses, uji_baru, tabel_utama, info_final
    print("Skor berdasarkan kedalaman pohon:\n", skor_baru.round(4).to_string(index=False))
    info_final = skor_baru.sort_values("gap", ascending=False).iloc[0]
    print("Gap train-test terbesar pada depth:", info_final["depth"], "sebesar", round(float(info_final["gap"]), 4))
    print("Jumlah training sample pada learning curve:", skor_akhir.tolist())
    for uji_baru, angka_proses in enumerate(skor_akhir):
        print(f"Sampel={angka_proses}: train={data_proses[:, uji_baru].mean():.3f}, validasi={berkas_mhs[:, uji_baru].mean():.3f}")
    tabel_utama = int(np.argmax(berkas_mhs.mean(axis=0)))
    print("Ukuran data dengan rerata validasi terbaik:", int(skor_akhir[tabel_utama]))
    print("Skor validasi terbaik:", round(float(berkas_mhs.mean(axis=0)[tabel_utama]), 4))
    assert len(jumlah_mhs) == len(skor_baru)
    assert np.isfinite(skor_baru[["train", "test", "gap"]].to_numpy()).all()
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


# langkah berikutnya
info_olah()

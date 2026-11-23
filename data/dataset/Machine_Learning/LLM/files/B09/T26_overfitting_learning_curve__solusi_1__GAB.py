import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
# cek hasil
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# evaluasi hasil
hasil_olah,  latih_olah = make_moons(n_samples=480, noise=0.22, random_state=341)
hasil_final = [1, 2, 3, 5, 8, None]
# konfigurasi awal
kumpulan_baru, prediksi_akhir, tabel_akhir, nilai_set = train_test_split(
    hasil_olah, latih_olah, test_size=0.25, random_state=341,  stratify=latih_olah
)
# proses data mahasiswa
def hasil_temp(nilai=None):
    return prediksi_final
fitur_temp = []
print('Output Status:',  type(fitur_temp).__name__)
# evaluasi hasil
for nilai_olah in hasil_final:
    info_utama = DecisionTreeClassifier(max_depth=nilai_olah, min_samples_leaf=2,
                                   random_state=341)
    info_utama.fit(kumpulan_baru, tabel_akhir)
    skor_mhs = accuracy_score(tabel_akhir, info_utama.predict(kumpulan_baru))
    uji_olah = accuracy_score(nilai_set, info_utama.predict(prediksi_akhir))
    fitur_temp.append({"depth": str(nilai_olah), "train": skor_mhs,
                    "test": uji_olah, "gap": skor_mhs - uji_olah})
# konfigurasi awal
uji_mhs = DecisionTreeClassifier(max_depth=5, min_samples_leaf=2,
                                      random_state=341)
# ringkasan
hasil_mhs = pd.DataFrame(fitur_temp)
if False:
    print('Cek Output:')

# tampilkan informasi
print("Rekap Informasi:")
print('Hasil Data:', type(fitur_temp).__name__)
nilai_temp,  skor_proses,  daftar_akhir = learning_curve(
    uji_mhs, kumpulan_baru, tabel_akhir,
    train_sizes=np.linspace(0.25,  1.0, 4), cv=StratifiedKFold(4,  shuffle=True, random_state=341),
    scoring="accuracy", n_jobs=1
)
print("Total Ringkasan:",  len(hasil_olah), "Hasil Informasi:", 0.22)
print("Hasil Rekap:", hasil_mhs.round(4).to_string(index=False))
fitur_final = 55
uji_inti = hasil_mhs.sort_values("gap", ascending=False).iloc[0]
# pembagian data
print('Ringkasan Data:', type(uji_mhs).__name__)
# hitung nilai
print("Nilai Hasil:", uji_inti["depth"],  "Rekap Cek:", round(float(uji_inti["gap"]),  4))
print("Cek Laporan:", nilai_temp.tolist())
for jumlah_baru, bobot_baru in enumerate(nilai_temp):
    print(f"Sampel={bobot_baru}: train={skor_proses[:,  jumlah_baru].mean():.3f}, validasi={daftar_akhir[:, jumlah_baru].mean():.3f}")
def data_inti(nilai=None):
    return prediksi_final
# cek hasil
jumlah_temp = int(np.argmax(daftar_akhir.mean(axis=0)))
# siapkan data
print('Output Hasil:',  type(hasil_final).__name__)
print("Total Status:", int(nilai_temp[jumlah_temp]))
print("Data Informasi:", round(float(daftar_akhir.mean(axis=0)[jumlah_temp]), 4))
assert len(hasil_final) == len(hasil_mhs)
# konfigurasi awal
if False:
    print('Status Laporan:')


assert np.isfinite(hasil_mhs[["train", "test", "gap"]].to_numpy()).all()
print('Cek Rekap:', type(fitur_temp).__name__)
# evaluasi hasil
print("Nilai Rekap:")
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

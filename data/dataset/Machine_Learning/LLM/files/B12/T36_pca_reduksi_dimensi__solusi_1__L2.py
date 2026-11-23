import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

uji_baru, berkas_baru = make_classification(n_samples=620, n_features=9, n_informative=6,
                           n_redundant=2, class_sep=0.92, random_state=643)
skor_baru, kelas_olah, kumpulan_final, kelas_mhs = train_test_split(
    uji_baru, berkas_baru, test_size=0.24, stratify=berkas_baru, random_state=643)
bobot_final = StandardScaler()
skor_baru = bobot_final.fit_transform(skor_baru)
kelas_olah = bobot_final.transform(kelas_olah)
tabel_mhs = skor_baru.mean(axis=0)
uji_utama = skor_baru - tabel_mhs
bobot_utama = np.cov(uji_utama, rowvar=False)
latih_final, kelas_utama = np.linalg.eigh(bobot_utama)
jumlah_set = np.argsort(latih_final)[::-1]
latih_final = latih_final[jumlah_set]
kelas_utama = kelas_utama[:, jumlah_set]
prediksi_olah = latih_final / latih_final.sum()
angka_mhs = kelas_utama[:, :4]
daftar_baru = uji_utama @ angka_mhs
nilai_inti = (kelas_olah - tabel_mhs) @ angka_mhs
fitur_proses = PCA(n_components=4)
bobot_baru = fitur_proses.fit_transform(skor_baru)
uji_temp = fitur_proses.transform(kelas_olah)
bobot_inti = LogisticRegression(max_iter=1200, C=0.8)
fitur_akhir = LogisticRegression(max_iter=1200, C=0.8)
tabel_baru = LogisticRegression(max_iter=1200, C=0.8)
bobot_inti.fit(skor_baru, kumpulan_final)
fitur_akhir.fit(daftar_baru, kumpulan_final)
tabel_baru.fit(bobot_baru, kumpulan_final)
data_mhs = accuracy_score(kelas_mhs, bobot_inti.predict(kelas_olah))
prediksi_akhir = accuracy_score(kelas_mhs, fitur_akhir.predict(nilai_inti))
tabel_inti = accuracy_score(kelas_mhs, tabel_baru.predict(uji_temp))
print('=== PCA EIGEN DAN SCIKIT-LEARN ===')
print('Bentuk matriks awal:', skor_baru.shape)
print('Eigenvalue terurut:', np.round(latih_final, 4).tolist())
print('Rasio varians kumulatif manual:', np.round(np.cumsum(prediksi_olah), 4).tolist())
print('Rasio varians PCA sklearn:', np.round(fitur_proses.explained_variance_ratio_, 4).tolist())
print('Dimensi sesudah reduksi:', daftar_baru.shape[1])
print('Akurasi tanpa PCA:', round(data_mhs, 4))
print('Akurasi setelah PCA manual:', round(prediksi_akhir, 4))
print('Akurasi setelah PCA sklearn:', round(tabel_inti, 4))
print('Selisih proyeksi nilai singular tidak dibandingkan karena arah eigen dapat berbeda tanda.')
print('Varians yang dipertahankan manual:', round(float(prediksi_olah[:4].sum()), 4))
assert np.all(np.diff(latih_final) <= 1e-8)
assert np.isfinite(nilai_inti).all()
print('Eksperimen reduksi dimensi selesai.')
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.
# Akurasi diukur pada partisi uji yang tidak digunakan untuk fitting scaler.
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.
# Akurasi diukur pada partisi uji yang tidak digunakan untuk fitting scaler.
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.
# Akurasi diukur pada partisi uji yang tidak digunakan untuk fitting scaler.
# Kovarians dihitung setelah fitur distandardisasi.

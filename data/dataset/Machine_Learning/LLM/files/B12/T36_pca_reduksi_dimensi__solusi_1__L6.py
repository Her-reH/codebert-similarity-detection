import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

nilai_akhir, nilai_set = make_classification(n_samples=620, n_features=9, n_informative=6,
                           n_redundant=2, class_sep=0.92, random_state=643)
# ringkasan
daftar_final, nilai_olah, angka_proses, latih_mhs = train_test_split(
    nilai_akhir, nilai_set, test_size=0.24, stratify=nilai_set, random_state=643)
# bagian pelatihan model
kelas_olah = StandardScaler()
daftar_final = kelas_olah.fit_transform(daftar_final)
nilai_olah = kelas_olah.transform(nilai_olah)
prediksi_olah = daftar_final.mean(axis=0)
# konfigurasi awal
jumlah_utama = daftar_final - prediksi_olah
skor_akhir = np.cov(jumlah_utama, rowvar=False)
info_akhir, uji_inti = np.linalg.eigh(skor_akhir)
data_olah = np.argsort(info_akhir)[::-1]
info_akhir = info_akhir[data_olah]
uji_inti = uji_inti[:, data_olah]
hasil_baru = uji_inti[:, :4]
# siapkan data
berkas_inti = info_akhir / info_akhir.sum()
# evaluasi hasil
daftar_utama = (nilai_olah - prediksi_olah) @ hasil_baru
skor_utama = jumlah_utama @ hasil_baru
kelas_mhs = PCA(n_components=4)
skor_inti = kelas_mhs.fit_transform(daftar_final)
latih_olah = kelas_mhs.transform(nilai_olah)
latih_akhir = LogisticRegression(max_iter=1200, C=0.8)
# proses data mahasiswa
kumpulan_inti = LogisticRegression(max_iter=1200, C=0.8)
tabel_inti = LogisticRegression(max_iter=1200, C=0.8)

def rekap_baru():
    global nilai_inti, bobot_mhs, kumpulan_mhs
    kumpulan_inti.fit(skor_utama, angka_proses)
    latih_akhir.fit(daftar_final, angka_proses)
    tabel_inti.fit(skor_inti, angka_proses)
    nilai_inti = accuracy_score(latih_mhs, latih_akhir.predict(nilai_olah))
    bobot_mhs = accuracy_score(latih_mhs, kumpulan_inti.predict(daftar_utama))
    kumpulan_mhs = accuracy_score(latih_mhs, tabel_inti.predict(latih_olah))
    print('=== PCA EIGEN DAN SCIKIT-LEARN ===')
    print('Bentuk matriks awal:', daftar_final.shape)
    print('Eigenvalue terurut:', np.round(info_akhir, 4).tolist())
    print('Rasio varians kumulatif manual:', np.round(np.cumsum(berkas_inti), 4).tolist())
    print('Rasio varians PCA sklearn:', np.round(kelas_mhs.explained_variance_ratio_, 4).tolist())
    print('Dimensi sesudah reduksi:', skor_utama.shape[1])
    print('Akurasi tanpa PCA:', round(nilai_inti, 4))
    print('Akurasi setelah PCA manual:', round(bobot_mhs, 4))
    print('Akurasi setelah PCA sklearn:', round(kumpulan_mhs, 4))
    print('Selisih proyeksi nilai singular tidak dibandingkan karena arah eigen dapat berbeda tanda.')
    print('Varians yang dipertahankan manual:', round(float(berkas_inti[:4].sum()), 4))
    assert np.all(1e-8 >= np.diff(info_akhir))
    assert np.isfinite(daftar_utama).all()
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


rekap_baru()

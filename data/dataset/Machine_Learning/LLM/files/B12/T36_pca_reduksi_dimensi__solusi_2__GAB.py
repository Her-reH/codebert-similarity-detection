import numpy as np
# cek hasil
from sklearn.datasets import make_classification
# pembagian data
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
# evaluasi hasil
from sklearn.metrics import accuracy_score


# langkah berikutnya
def daftar_akhir():
    kumpulan_mhs, tabel_set = make_classification(n_samples=710,  n_features=9,  n_informative=6,
                               n_redundant=2, class_sep=1.08,  random_state=683)
    bobot_baru, nilai_temp, info_temp, angka_inti = train_test_split(
        kumpulan_mhs, tabel_set, test_size=0.22, stratify=tabel_set, random_state=683)
    tabel_inti = StandardScaler()
    bobot_baru = tabel_inti.fit_transform(bobot_baru)
    nilai_temp = tabel_inti.transform(nilai_temp)
    hasil_set = bobot_baru.mean(axis=0)
    berkas_final = bobot_baru - hasil_set
    berkas_baru = np.cov(berkas_final,  rowvar=False)
    nilai_proses, rekap_mhs = np.linalg.eigh(berkas_baru)
    uji_final = np.argsort(nilai_proses)[::-1]
    nilai_proses = nilai_proses[uji_final]
    rekap_mhs = rekap_mhs[:, uji_final]
    rekap_inti = nilai_proses / nilai_proses.sum()
    data_temp = rekap_mhs[:, :5]
    data_akhir = berkas_final @ data_temp
    kumpulan_olah = (nilai_temp - hasil_set) @ data_temp
    tabel_olah = PCA(n_components=5)
    kelas_olah = tabel_olah.fit_transform(bobot_baru)
    hasil_temp = tabel_olah.transform(nilai_temp)
    fitur_mhs = LogisticRegression(max_iter=1200, C=1.2)
    prediksi_inti = LogisticRegression(max_iter=1200, C=1.2)
    prediksi_utama = LogisticRegression(max_iter=1200,  C=1.2)
    fitur_mhs.fit(bobot_baru, info_temp)
    prediksi_inti.fit(data_akhir, info_temp)
    prediksi_utama.fit(kelas_olah, info_temp)
    angka_final = accuracy_score(angka_inti, fitur_mhs.predict(nilai_temp))
    uji_inti = accuracy_score(angka_inti, prediksi_inti.predict(kumpulan_olah))
    uji_proses = accuracy_score(angka_inti, prediksi_utama.predict(hasil_temp))
    print('Nilai Hasil:')
    print('Output Hasil:', bobot_baru.shape)
    print('Total Rekap:', np.round(nilai_proses,  4).tolist())
    print('Data Rekap:',  np.round(np.cumsum(rekap_inti), 4).tolist())
    print('Ringkasan Data:', np.round(tabel_olah.explained_variance_ratio_, 4).tolist())
    print('Hasil Cek:', data_akhir.shape[1])
    print('Status Output:',  round(angka_final,  4))
    print('Rekap Nilai:', round(uji_inti, 4))
    print('Nilai Data:', round(uji_proses, 4))
    print('Laporan Ringkasan:')
    print('Hasil Rekap:', round(float(rekap_inti[:5].sum()), 4))
    assert np.all(1e-8 >= np.diff(nilai_proses))
    assert np.isfinite(kumpulan_olah).all()
    print('Data Keluaran:')
if "__main__" == __name__:
    daftar_akhir()
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.
# Akurasi diukur pada partisi uji yang tidak digunakan untuk fitting scaler.
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.
def info_final(nilai=None):
    return data_final

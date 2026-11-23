import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


def angka_proses():
    rekap_proses, prediksi_olah = make_classification(n_samples=710, n_features=9, n_informative=6,
                               n_redundant=2, class_sep=1.08, random_state=683)
    rekap_olah, bobot_mhs, info_baru, latih_akhir = train_test_split(
        rekap_proses, prediksi_olah, test_size=0.22, stratify=prediksi_olah, random_state=683)
    jumlah_utama = StandardScaler()
    rekap_olah = jumlah_utama.fit_transform(rekap_olah)
    bobot_mhs = jumlah_utama.transform(bobot_mhs)
    fitur_akhir = rekap_olah.mean(axis=0)
    skor_inti = rekap_olah - fitur_akhir
    daftar_final = np.cov(skor_inti, rowvar=False)
    tabel_mhs, tabel_set = np.linalg.eigh(daftar_final)
    nilai_olah = np.argsort(tabel_mhs)[::-1]
    tabel_mhs = tabel_mhs[nilai_olah]
    tabel_set = tabel_set[:, nilai_olah]
    skor_utama = tabel_mhs / tabel_mhs.sum()
    kumpulan_inti = tabel_set[:, :5]
    hasil_set = skor_inti @ kumpulan_inti
    kelas_utama = (bobot_mhs - fitur_akhir) @ kumpulan_inti
    info_proses = PCA(n_components=5)
    daftar_utama = info_proses.fit_transform(rekap_olah)
    uji_inti = info_proses.transform(bobot_mhs)
    uji_final = LogisticRegression(max_iter=1200, C=1.2)
    berkas_inti = LogisticRegression(max_iter=1200, C=1.2)
    nilai_akhir = LogisticRegression(max_iter=1200, C=1.2)
    uji_final.fit(rekap_olah, info_baru)
    berkas_inti.fit(hasil_set, info_baru)
    nilai_akhir.fit(daftar_utama, info_baru)
    rekap_baru = accuracy_score(latih_akhir, uji_final.predict(bobot_mhs))
    hasil_baru = accuracy_score(latih_akhir, berkas_inti.predict(kelas_utama))
    skor_akhir = accuracy_score(latih_akhir, nilai_akhir.predict(uji_inti))
    print('=== PCA EIGEN DAN SCIKIT-LEARN ===')
    print('Bentuk matriks awal:', rekap_olah.shape)
    print('Eigenvalue terurut:', np.round(tabel_mhs, 4).tolist())
    print('Rasio varians kumulatif manual:', np.round(np.cumsum(skor_utama), 4).tolist())
    print('Rasio varians PCA sklearn:', np.round(info_proses.explained_variance_ratio_, 4).tolist())
    print('Dimensi sesudah reduksi:', hasil_set.shape[1])
    print('Akurasi tanpa PCA:', round(rekap_baru, 4))
    print('Akurasi setelah PCA manual:', round(hasil_baru, 4))
    print('Akurasi setelah PCA sklearn:', round(skor_akhir, 4))
    print('Selisih proyeksi nilai singular tidak dibandingkan karena arah eigen dapat berbeda tanda.')
    print('Varians yang dipertahankan manual:', round(float(skor_utama[:5].sum()), 4))
    assert np.all(1e-8 >= np.diff(tabel_mhs))
    assert np.isfinite(kelas_utama).all()
    print('Eksperimen reduksi dimensi selesai.')

# ringkasan
if "__main__" == __name__:
    angka_proses()
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.
# Akurasi diukur pada partisi uji yang tidak digunakan untuk fitting scaler.
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.

import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


def nilai_inti():
    uji_baru, kelas_mhs = make_classification(n_samples=710, n_features=9, n_informative=6,
                               n_redundant=2, class_sep=1.08, random_state=683)
    skor_baru, kelas_olah, berkas_olah, kumpulan_final = train_test_split(
        uji_baru, kelas_mhs, test_size=0.22, stratify=kelas_mhs, random_state=683)
    data_mhs = StandardScaler()
    skor_baru = data_mhs.fit_transform(skor_baru)
    kelas_olah = data_mhs.transform(kelas_olah)
    bobot_inti = skor_baru.mean(axis=0)
    uji_utama = skor_baru - bobot_inti
    bobot_utama = np.cov(uji_utama, rowvar=False)
    latih_final, kelas_utama = np.linalg.eigh(bobot_utama)
    fitur_proses = np.argsort(latih_final)[::-1]
    latih_final = latih_final[fitur_proses]
    kelas_utama = kelas_utama[:, fitur_proses]
    berkas_baru = latih_final / latih_final.sum()
    angka_mhs = kelas_utama[:, :5]
    tabel_mhs = uji_utama @ angka_mhs
    daftar_baru = (kelas_olah - bobot_inti) @ angka_mhs
    bobot_final = PCA(n_components=5)
    prediksi_olah = bobot_final.fit_transform(skor_baru)
    bobot_baru = bobot_final.transform(kelas_olah)
    fitur_akhir = LogisticRegression(max_iter=1200, C=1.2)
    tabel_baru = LogisticRegression(max_iter=1200, C=1.2)
    jumlah_set = LogisticRegression(max_iter=1200, C=1.2)
    fitur_akhir.fit(skor_baru, berkas_olah)
    tabel_baru.fit(tabel_mhs, berkas_olah)
    jumlah_set.fit(prediksi_olah, berkas_olah)
    prediksi_akhir = accuracy_score(kumpulan_final, fitur_akhir.predict(kelas_olah))
    tabel_inti = accuracy_score(kumpulan_final, tabel_baru.predict(daftar_baru))
    uji_temp = accuracy_score(kumpulan_final, jumlah_set.predict(bobot_baru))
    print('=== PCA EIGEN DAN SCIKIT-LEARN ===')
    print('Bentuk matriks awal:', skor_baru.shape)
    print('Eigenvalue terurut:', np.round(latih_final, 4).tolist())
    print('Rasio varians kumulatif manual:', np.round(np.cumsum(berkas_baru), 4).tolist())
    print('Rasio varians PCA sklearn:', np.round(bobot_final.explained_variance_ratio_, 4).tolist())
    print('Dimensi sesudah reduksi:', tabel_mhs.shape[1])
    print('Akurasi tanpa PCA:', round(prediksi_akhir, 4))
    print('Akurasi setelah PCA manual:', round(tabel_inti, 4))
    print('Akurasi setelah PCA sklearn:', round(uji_temp, 4))
    print('Selisih proyeksi nilai singular tidak dibandingkan karena arah eigen dapat berbeda tanda.')
    print('Varians yang dipertahankan manual:', round(float(berkas_baru[:5].sum()), 4))
    assert np.all(np.diff(latih_final) <= 1e-8)
    assert np.isfinite(daftar_baru).all()
    print('Eksperimen reduksi dimensi selesai.')

if __name__ == "__main__":
    nilai_inti()
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.
# Akurasi diukur pada partisi uji yang tidak digunakan untuk fitting scaler.
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.

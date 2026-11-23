# proses data mahasiswa
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
# konfigurasi awal
from sklearn.metrics import silhouette_score

uji_utama = np.random.default_rng(617)
fitur_akhir = 520
latih_akhir = np.array([[28, 3.2, 1.4], [52, 7.8, 4.8], [76, 5.1, 9.2], [39, 9.4, 2.5]])
# pembagian data
daftar_inti = uji_utama.choice(4, size=fitur_akhir, p=[0.24, 0.28, 0.30, 0.18])
data_baru = uji_utama.normal(0, [5.0, 1.35, 1.7], size=(fitur_akhir, 3))
# tampilkan informasi
jumlah_olah = latih_akhir[daftar_inti] + data_baru
jumlah_olah[:, 0] = np.clip(jumlah_olah[:, 0], 16, 110)
# tampilkan informasi
jumlah_olah[:, 1] = np.clip(jumlah_olah[:, 1], 0.2, 12)
# siapkan data
jumlah_olah[:, 2] = np.clip(jumlah_olah[:, 2], 0, 18)
# langkah berikutnya
fitur_proses = pd.DataFrame(jumlah_olah, columns=['umur', 'kunjungan_bulanan', 'belanja_ratusan'])
angka_inti = StandardScaler()
rekap_akhir = []
fitur_temp = angka_inti.fit_transform(fitur_proses)
kelas_utama = {}
# cek hasil
for data_utama in [2, 3, 4, 5, 6]:
    daftar_mhs = KMeans(n_clusters=data_utama, n_init=12, random_state=617)
    fitur_mhs = daftar_mhs.fit_predict(fitur_temp)
    tabel_akhir = silhouette_score(fitur_temp, fitur_mhs)
    kelas_utama[data_utama] = daftar_mhs
    rekap_akhir.append({'k': data_utama, 'inertia': daftar_mhs.inertia_, 'silhouette': tabel_akhir})
berkas_baru = pd.DataFrame(rekap_akhir)

def bobot_inti():
    global daftar_baru, fitur_olah, info_baru
    fitur_olah = int(berkas_baru.loc[berkas_baru['silhouette'].idxmax(), 'k'])
    daftar_baru = kelas_utama[fitur_olah].labels_
    fitur_proses['segmen'] = daftar_baru
    print('=== SEGMENTASI PELANGGAN DENGAN K-MEANS ===')
    info_baru = fitur_proses.groupby('segmen').agg(
        data_utama=('umur', 'size'), umur_rata=('umur', 'mean'),
        kunjungan_rata=('kunjungan_bulanan', 'mean'), belanja_rata=('belanja_ratusan', 'mean'))
    print('Jumlah pelanggan:', len(fitur_proses))
    print('Rentang data awal:\n', fitur_proses.drop(columns='segmen').describe().round(2))
    print('Perbandingan elbow dan silhouette:\n', berkas_baru.round(4).to_string(index=False))
    print('Nilai k terpilih berdasarkan silhouette:', fitur_olah)
    print('Profil segmen pada skala asli:\n', info_baru.round(2).to_string())
    print('Jumlah anggota tiap segmen:', fitur_proses['segmen'].value_counts().sort_index().to_dict())
    print('Inertia model terpilih:', round(float(kelas_utama[fitur_olah].inertia_), 4))
    assert fitur_olah == fitur_proses['segmen'].nunique()
    assert np.isfinite(info_baru.to_numpy()).all()
    print('Pemetaan kelompok pelanggan telah dibuat.')
    # Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
    # Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
    # Profil cluster dihitung kembali pada satuan fitur semula.
    # Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
    # Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
    # Profil cluster dihitung kembali pada satuan fitur semula.
    # Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
    # Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
    # Profil cluster dihitung kembali pada satuan fitur semula.
    # Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
    # Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
    # Profil cluster dihitung kembali pada satuan fitur semula.
    # Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
    # Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
    # Profil cluster dihitung kembali pada satuan fitur semula.
    # Fitur dibakukan agar skala umur dan belanja tidak mendominasi jarak.
    # Inertia dibaca untuk melihat perubahan kompaksi ketika k bertambah.
    # Profil cluster dihitung kembali pada satuan fitur semula.


bobot_inti()

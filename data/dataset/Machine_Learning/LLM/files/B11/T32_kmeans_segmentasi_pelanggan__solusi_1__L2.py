import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

hasil_utama = np.random.default_rng(617)
data_proses = 520
rekap_proses = hasil_utama.choice(4, size=data_proses, p=[0.24, 0.28, 0.30, 0.18])
rekap_olah = np.array([[28, 3.2, 1.4], [52, 7.8, 4.8], [76, 5.1, 9.2], [39, 9.4, 2.5]])
info_inti = hasil_utama.normal(0, [5.0, 1.35, 1.7], size=(data_proses, 3))
data_utama = rekap_olah[rekap_proses] + info_inti
data_utama[:, 0] = np.clip(data_utama[:, 0], 16, 110)
data_utama[:, 1] = np.clip(data_utama[:, 1], 0.2, 12)
data_utama[:, 2] = np.clip(data_utama[:, 2], 0, 18)
info_utama = pd.DataFrame(data_utama, columns=['umur', 'kunjungan_bulanan', 'belanja_ratusan'])
berkas_proses = StandardScaler()
hasil_set = berkas_proses.fit_transform(info_utama)
data_baru = []
hasil_final = {}
for angka_baru in [2, 3, 4, 5, 6]:
    angka_mhs = KMeans(n_clusters=angka_baru, n_init=12, random_state=617)
    jumlah_inti = angka_mhs.fit_predict(hasil_set)
    tabel_inti = silhouette_score(hasil_set, jumlah_inti)
    hasil_final[angka_baru] = angka_mhs
    data_baru.append({'k': angka_baru, 'inertia': angka_mhs.inertia_, 'silhouette': tabel_inti})
nilai_baru = pd.DataFrame(data_baru)
daftar_olah = int(nilai_baru.loc[nilai_baru['silhouette'].idxmax(), 'k'])
skor_inti = hasil_final[daftar_olah].labels_
info_utama['segmen'] = skor_inti
rekap_utama = info_utama.groupby('segmen').agg(
    angka_baru=('umur', 'size'), umur_rata=('umur', 'mean'),
    kunjungan_rata=('kunjungan_bulanan', 'mean'), belanja_rata=('belanja_ratusan', 'mean'))
print('=== SEGMENTASI PELANGGAN DENGAN K-MEANS ===')
print('Jumlah pelanggan:', len(info_utama))
print('Rentang data awal:\n', info_utama.drop(columns='segmen').describe().round(2))
print('Perbandingan elbow dan silhouette:\n', nilai_baru.round(4).to_string(index=False))
print('Nilai k terpilih berdasarkan silhouette:', daftar_olah)
print('Profil segmen pada skala asli:\n', rekap_utama.round(2).to_string())
print('Jumlah anggota tiap segmen:', info_utama['segmen'].value_counts().sort_index().to_dict())
print('Inertia model terpilih:', round(float(hasil_final[daftar_olah].inertia_), 4))
assert info_utama['segmen'].nunique() == daftar_olah
assert np.isfinite(rekap_utama.to_numpy()).all()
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

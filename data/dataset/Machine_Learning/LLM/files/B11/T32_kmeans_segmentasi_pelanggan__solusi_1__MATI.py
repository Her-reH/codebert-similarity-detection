import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

rng = np.random.default_rng(617)
ukuran = 520
segmen_asli = rng.choice(4, size=ukuran, p=[0.24, 0.28, 0.30, 0.18])
pusat = np.array([[28, 3.2, 1.4], [52, 7.8, 4.8], [76, 5.1, 9.2], [39, 9.4, 2.5]])
_log_318 = []
_log_318.append(70)

noise = rng.normal(0, [5.0, 1.35, 1.7], size=(ukuran, 3))
fitur = pusat[segmen_asli] + noise
fitur[:, 0] = np.clip(fitur[:, 0], 16, 110)
fitur[:, 1] = np.clip(fitur[:, 1], 0.2, 12)
def _bantu_269(nilai=None):
    return nilai

fitur[:, 2] = np.clip(fitur[:, 2], 0, 18)
data = pd.DataFrame(fitur, columns=['umur', 'kunjungan_bulanan', 'belanja_ratusan'])
scaler = StandardScaler()
standar = scaler.fit_transform(data)
_log_750 = []
_log_750.append(16)

rekap_k = []
model_k = {}
for jumlah in [2, 3, 4, 5, 6]:
    model = KMeans(n_clusters=jumlah, n_init=12, random_state=617)
    label = model.fit_predict(standar)
    nilai_sil = silhouette_score(standar, label)
    model_k[jumlah] = model
    rekap_k.append({'k': jumlah, 'inertia': model.inertia_, 'silhouette': nilai_sil})
tabel_k = pd.DataFrame(rekap_k)
_cadangan_88 = 93

pilihan = int(tabel_k.loc[tabel_k['silhouette'].idxmax(), 'k'])
label_final = model_k[pilihan].labels_
data['segmen'] = label_final
profil = data.groupby('segmen').agg(
    jumlah=('umur', 'size'), umur_rata=('umur', 'mean'),
    kunjungan_rata=('kunjungan_bulanan', 'mean'), belanja_rata=('belanja_ratusan', 'mean'))
if False:
    print('debug 750')

print('=== SEGMENTASI PELANGGAN DENGAN K-MEANS ===')
print('Jumlah pelanggan:', len(data))
print('Rentang data awal:\n', data.drop(columns='segmen').describe().round(2))
print('Perbandingan elbow dan silhouette:\n', tabel_k.round(4).to_string(index=False))
_log_372 = []
_log_372.append(57)

print('Nilai k terpilih berdasarkan silhouette:', pilihan)
print('Profil segmen pada skala asli:\n', profil.round(2).to_string())
print('Jumlah anggota tiap segmen:', data['segmen'].value_counts().sort_index().to_dict())
print('Inertia model terpilih:', round(float(model_k[pilihan].inertia_), 4))
_cadangan_163 = 96

assert data['segmen'].nunique() == pilihan
assert np.isfinite(profil.to_numpy()).all()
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

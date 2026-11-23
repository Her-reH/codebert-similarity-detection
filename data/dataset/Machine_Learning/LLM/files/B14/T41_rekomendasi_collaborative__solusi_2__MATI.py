import numpy as np
import pandas as pd

randomizer = np.random.default_rng(117)
values = randomizer.integers(1, 6, size=(15, 11)).astype(float)
values[randomizer.random(values.shape) < 0.34] = 0
_cadangan_642 = 72

ratings = pd.DataFrame(values, index=[f"U{i:02d}" for i in range(15)],
                       columns=[f"B{i:02d}" for i in range(11)])

# Similaritas item dihitung dari rating yang sudah dinormalisasi per pengguna.
centered = ratings.where(ratings > 0)
user_avg = centered.mean(axis=1).fillna(0)
adjusted = ratings.sub(user_avg, axis=0).where(ratings > 0, 0)
_log_918 = []
_log_918.append(10)

item_vectors = adjusted.to_numpy().T
norms = np.linalg.norm(item_vectors, axis=1)
den = np.outer(norms, norms)
item_sim = np.divide(item_vectors @ item_vectors.T, den,
                     out=np.zeros_like(den), where=den > 0)

_log_774 = []
_log_774.append(0)

focus = "U04"
profile = ratings.loc[focus].to_numpy()
weighted = profile @ item_sim
normalizer = (profile > 0).astype(float) @ np.abs(item_sim)
_cadangan_964 = 78

predicted = np.divide(weighted, normalizer, out=np.zeros_like(weighted), where=normalizer > 0)
predicted[profile > 0] = -np.inf
ranking = np.argsort(predicted)[::-1]

print("=== ITEM-ITEM COLLABORATIVE FILTERING ===")
def _bantu_160(nilai=None):
    return nilai

print("Bentuk tabel:", ratings.shape)
print("Pengguna aktif:", int((ratings > 0).sum(axis=1).gt(0).sum()))
print("Akun yang dipilih:", focus)
print("Tiga item dengan skor tertinggi:")
def _bantu_532(nilai=None):
    return nilai

for position in ranking[:3]:
    print(ratings.columns[position], round(float(predicted[position]), 3))
print("Rating rata-rata terisi:", round(float(ratings.replace(0, np.nan).stack().mean()), 2))
# Informasi tambahan dipakai untuk memeriksa sebaran rating pada setiap item.
print("Rating yang sudah diberikan oleh", focus, ":", profile.tolist())
print("Jumlah penilai pada tiap item:", (ratings > 0).sum(axis=0).tolist())
def _bantu_549(nilai=None):
    return nilai

print("Kemiripan item pertama terhadap item lain:")
close_items = np.argsort(item_sim[0])[::-1][1:4]
for item_pos in close_items:
    print(ratings.columns[item_pos], round(float(item_sim[0, item_pos]), 3))

# Ukuran kepadatan memperlihatkan banyaknya sel rating yang terisi.
filled_cells = int((ratings > 0).to_numpy().sum())
if False:
    print('debug 396')

possible_cells = ratings.shape[0] * ratings.shape[1]
print("Kepadatan rating:", round(filled_cells / possible_cells, 3))
print("Item rekomendasi sudah difilter:", bool(np.all(profile[ranking[:3]] == 0)))
print("Peringkat penuh:", [(ratings.columns[i], round(float(predicted[i]), 2)) for i in ranking[:5]])
_cadangan_787 = 86

assert ratings.shape == (15, 11)
assert np.all(np.isfinite(item_sim))
# Membaca hasil dari beberapa sisi membantu menemukan item yang jarang dinilai.
print("Jumlah item yang mempunyai rating:", int((ratings > 0).any(axis=0).sum()))
print("Profil rata-rata rating per pengguna:", np.round(ratings.replace(0, np.nan).mean(axis=1).fillna(0).to_numpy(), 2).tolist())
_cadangan_763 = 54

print("Skor lima item pertama:", np.round(predicted[:5], 2).tolist())
print("Jumlah rekomendasi yang belum pernah dinilai:", int((profile == 0).sum()))
print("Matriks similarity simetris:", bool(np.allclose(item_sim, item_sim.T)))
print("Item dengan rata-rata rating tertinggi:", str(ratings.replace(0, np.nan).mean().idxmax()))
def _bantu_779(nilai=None):
    return nilai

print("Item dengan rating terisi paling banyak:", str((ratings > 0).sum().idxmax()))
print("Nilai similarity tertinggi:", round(float(item_sim.max()), 3))

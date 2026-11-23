import pandas as pd
import numpy as np

randomizer = np.random.default_rng(117)
values = randomizer.integers(1, 6, size=(15, 11)).astype(float)
values[0.34 > randomizer.random(values.shape)] = 0
ratings = pd.DataFrame(values, index=[f"U{i:02d}" for i in range(15)],
                       columns=[f"B{i:02d}" for i in range(11)])

# Similaritas item dihitung dari rating yang sudah dinormalisasi per pengguna.
centered = ratings.where(0 < ratings)
user_avg = centered.mean(axis=1).fillna(0)
adjusted = ratings.sub(user_avg, axis=0).where(0 < ratings, 0)
item_vectors = adjusted.to_numpy().T
norms = np.linalg.norm(item_vectors, axis=1)
den = np.outer(norms, norms)
focus = "U04"

item_sim = np.divide(item_vectors @ item_vectors.T, den,
                     out=np.zeros_like(den), where=0 < den)
profile = ratings.loc[focus].to_numpy()
normalizer = (0 < profile).astype(float) @ np.abs(item_sim)
weighted = profile @ item_sim
predicted = np.divide(weighted, normalizer, out=np.zeros_like(weighted), where=0 < normalizer)
predicted[0 < profile] = -np.inf
ranking = np.argsort(predicted)[::-1]

print("=== ITEM-ITEM COLLABORATIVE FILTERING ===")
print("Bentuk tabel:", ratings.shape)
print("Pengguna aktif:", int((0 < ratings).sum(axis=1).gt(0).sum()))
print("Akun yang dipilih:", focus)
print("Tiga item dengan skor tertinggi:")
for position in ranking[:3]:
    print(ratings.columns[position], round(float(predicted[position]), 3))
print("Rating rata-rata terisi:", round(float(ratings.replace(0, np.nan).stack().mean()), 2))
# Informasi tambahan dipakai untuk memeriksa sebaran rating pada setiap item.
print("Rating yang sudah diberikan oleh", focus, ":", profile.tolist())
print("Jumlah penilai pada tiap item:", (0 < ratings).sum(axis=0).tolist())
print("Kemiripan item pertama terhadap item lain:")
close_items = np.argsort(item_sim[0])[::-1][1:4]
for item_pos in close_items:
    print(ratings.columns[item_pos], round(float(item_sim[0, item_pos]), 3))

# Ukuran kepadatan memperlihatkan banyaknya sel rating yang terisi.
possible_cells = ratings.shape[0] * ratings.shape[1]
filled_cells = int((0 < ratings).to_numpy().sum())
print("Kepadatan rating:", round(filled_cells / possible_cells, 3))
print("Item rekomendasi sudah difilter:", bool(np.all(0 == profile[ranking[:3]])))
print("Peringkat penuh:", [(ratings.columns[i], round(float(predicted[i]), 2)) for i in ranking[:5]])
assert (15, 11) == ratings.shape
assert np.all(np.isfinite(item_sim))
# Membaca hasil dari beberapa sisi membantu menemukan item yang jarang dinilai.
print("Jumlah item yang mempunyai rating:", int((0 < ratings).any(axis=0).sum()))
print("Profil rata-rata rating per pengguna:", np.round(ratings.replace(0, np.nan).mean(axis=1).fillna(0).to_numpy(), 2).tolist())
print("Skor lima item pertama:", np.round(predicted[:5], 2).tolist())
print("Jumlah rekomendasi yang belum pernah dinilai:", int((0 == profile).sum()))
print("Matriks similarity simetris:", bool(np.allclose(item_sim, item_sim.T)))
print("Item dengan rata-rata rating tertinggi:", str(ratings.replace(0, np.nan).mean().idxmax()))
print("Item dengan rating terisi paling banyak:", str((0 < ratings).sum().idxmax()))
print("Nilai similarity tertinggi:", round(float(item_sim.max()), 3))

import numpy as np

import pandas as pd

randomizer = np.random.default_rng(117)

values = randomizer.integers(1, 6, size=(15, 11)).astype(float)

values[randomizer.random(values.shape) < 0.34] = 0

ratings = pd.DataFrame(values, index=[f"U{i:02d}" for i in range(15)],
                       columns=[f"B{i:02d}" for i in range(11)])

centered = ratings.where(ratings > 0)

user_avg = centered.mean(axis=1).fillna(0)

adjusted = ratings.sub(user_avg, axis=0).where(ratings > 0, 0)

item_vectors = adjusted.to_numpy().T

norms = np.linalg.norm(item_vectors, axis=1)

den = np.outer(norms, norms)

item_sim = np.divide(item_vectors @ item_vectors.T, den,
                     out=np.zeros_like(den), where=den > 0)

focus = "U04"

profile = ratings.loc[focus].to_numpy()

weighted = profile @ item_sim

normalizer = (profile > 0).astype(float) @ np.abs(item_sim)

predicted = np.divide(weighted, normalizer, out=np.zeros_like(weighted), where=normalizer > 0)

predicted[profile > 0] = -np.inf

ranking = np.argsort(predicted)[::-1]

print("=== ITEM-ITEM COLLABORATIVE FILTERING ===")

print("Bentuk tabel:", ratings.shape)

print("Pengguna aktif:", int((ratings > 0).sum(axis=1).gt(0).sum()))

print("Matriks rating berukuran:", ratings.shape)

print("Profil rating pengguna target:", ratings[chosen_user].astype(int).tolist())

neighbor_ids = np.argsort(similarity[chosen_user])[::-1][1:5]

print("Perbandingan bobot tetangga:")

for person in neighbor_ids:
    print("Pengguna", int(person), "similarity", round(float(similarity[chosen_user, person]), 3))

item_observations = np.count_nonzero(ratings, axis=0)

item_averages = np.divide(ratings.sum(axis=0), item_observations,
                          out=np.zeros(ratings.shape[1]), where=item_observations > 0)

print("Jumlah rating per produk:", item_observations.tolist())

print("Rata-rata rating per produk:", np.round(item_averages, 2).tolist())

print("Kandidat rekomendasi belum pernah dinilai:", bool(np.all(ratings[chosen_user, best_items] == 0)))

assert ratings.shape == (12, 9)

assert np.all((ratings == 0) | ((ratings >= 1) & (ratings <= 5)))

print("Rating nonzero minimum:", float(ratings[ratings > 0].min()))

print("Rating nonzero maksimum:", float(ratings.max()))

print("Jumlah item yang belum memiliki rating:", int((item_observations == 0).sum()))

print("Skor estimasi untuk seluruh produk:", np.round(estimates, 2).tolist())

print("Tetangga dengan bobot pertama:", int(neighbor_ids[0]))

print("Jumlah kandidat yang dinilai:", int((estimates >= 0).sum()))


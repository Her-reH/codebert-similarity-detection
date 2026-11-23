import numpy as np

rng = np.random.default_rng(41)

ratings = rng.integers(1, 6, size=(12, 9)).astype(float)

ratings[rng.random(ratings.shape) < 0.38] = 0

def user_similarity(data):
    lengths = np.linalg.norm(data, axis=1)
    denominator = np.outer(lengths, lengths)
    numerator = data @ data.T
    return np.divide(numerator, denominator, out=np.zeros_like(numerator), where=denominator != 0)

def predict_for_user(data, similarities, person):
    weights = similarities[person].copy()
    weights[person] = 0
    predicted = weights @ data
    scale = np.abs(weights) @ (data > 0)
    return np.divide(predicted, scale, out=np.zeros(data.shape[1]), where=scale > 0)

similarity = user_similarity(ratings)

chosen_user = 3

estimates = predict_for_user(ratings, similarity, chosen_user)

estimates[ratings[chosen_user] > 0] = -1

best_items = np.argsort(estimates)[::-1][:3]

print("=== REKOMENDASI BERDASARKAN KEMIRIPAN PENGGUNA ===")

print("Jumlah pengguna:", ratings.shape[0])

print("Jumlah produk:", ratings.shape[1])

print("Rating yang tersedia:", int(np.count_nonzero(ratings)))

print("Pengguna target:", chosen_user)

print("Tetangga paling mirip:", np.argsort(similarity[chosen_user])[::-1][1:4].tolist())

for product in best_items:
    print(f"Produk {product} diperkirakan mendapat rating {estimates[product]:.2f}")

print("Akun yang dipilih:", focus)

print("Tiga item dengan skor tertinggi:")

for position in ranking[:3]:
    print(ratings.columns[position], round(float(predicted[position]), 3))

print("Rating rata-rata terisi:", round(float(ratings.replace(0, np.nan).stack().mean()), 2))

print("Rating yang sudah diberikan oleh", focus, ":", profile.tolist())

print("Jumlah penilai pada tiap item:", (ratings > 0).sum(axis=0).tolist())

print("Kemiripan item pertama terhadap item lain:")

close_items = np.argsort(item_sim[0])[::-1][1:4]

for item_pos in close_items:
    print(ratings.columns[item_pos], round(float(item_sim[0, item_pos]), 3))

filled_cells = int((ratings > 0).to_numpy().sum())

possible_cells = ratings.shape[0] * ratings.shape[1]

print("Kepadatan rating:", round(filled_cells / possible_cells, 3))

print("Item rekomendasi sudah difilter:", bool(np.all(profile[ranking[:3]] == 0)))

print("Peringkat penuh:", [(ratings.columns[i], round(float(predicted[i]), 2)) for i in ranking[:5]])

assert ratings.shape == (15, 11)

assert np.all(np.isfinite(item_sim))

print("Jumlah item yang mempunyai rating:", int((ratings > 0).any(axis=0).sum()))

print("Profil rata-rata rating per pengguna:", np.round(ratings.replace(0, np.nan).mean(axis=1).fillna(0).to_numpy(), 2).tolist())

print("Skor lima item pertama:", np.round(predicted[:5], 2).tolist())

print("Jumlah rekomendasi yang belum pernah dinilai:", int((profile == 0).sum()))

print("Matriks similarity simetris:", bool(np.allclose(item_sim, item_sim.T)))

print("Item dengan rata-rata rating tertinggi:", str(ratings.replace(0, np.nan).mean().idxmax()))

print("Item dengan rating terisi paling banyak:", str((ratings > 0).sum().idxmax()))

print("Nilai similarity tertinggi:", round(float(item_sim.max()), 3))


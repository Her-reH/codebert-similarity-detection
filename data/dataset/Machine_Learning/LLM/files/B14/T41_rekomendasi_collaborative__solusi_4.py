import numpy as np

rng = np.random.default_rng(346)
score_table = rng.integers(1, 6, size=(14, 12))
active = rng.random(score_table.shape) > 0.36
bought = (score_table >= 3) & active

# Interaksi diubah menjadi data biner, kemudian dihitung Jaccard antarpasangan item.
item_user = bought.T
item_count = item_user.sum(axis=1)
intersection = item_user.astype(int) @ item_user.astype(int).T
union = item_count[:, None] + item_count[None, :] - intersection
similarity = np.divide(intersection, union, out=np.zeros_like(union, dtype=float), where=union != 0)

customer = 6
history = np.flatnonzero(bought[customer])
if history.size:
    contribution = similarity[history].sum(axis=0)
else:
    contribution = np.zeros(bought.shape[1])
contribution[bought[customer]] = -1
suggestions = np.argsort(contribution)[::-1][:4]

print("=== REKOMENDASI DARI KEMUNCULAN BERSAMA ===")
print("Pelanggan terpilih:", customer)
print("Jumlah produk pada riwayat:", len(history))
print("Produk yang pernah dipilih:", history.tolist())
print("Daftar rekomendasi berdasarkan Jaccard:")
for idx in suggestions:
    print(f"Produk-{idx + 1}: skor {contribution[idx]:.3f}")
print("Kepadatan interaksi:", round(float(bought.mean()), 3))
# Laporan frekuensi memberi konteks terhadap nilai kemiripan Jaccard.
item_frequency = bought.sum(axis=0)
print("Frekuensi pembelian setiap produk:", item_frequency.tolist())
print("Produk yang ada pada keranjang target:", [int(x) for x in history])
print("Kemiripan dari produk pertama yang dibeli:")
if history.size:
    related = np.argsort(similarity[history[0]])[::-1][1:5]
    for product_id in related:
        print("Produk", int(product_id + 1), "nilai Jaccard", round(float(similarity[history[0], product_id]), 3))

suggested_mask = np.zeros(bought.shape[1], dtype=bool)
suggested_mask[suggestions] = True
print("Jumlah produk berbeda yang direkomendasikan:", int(suggested_mask.sum()))
print("Produk dengan interaksi terbanyak:", int(np.argmax(item_frequency) + 1))
print("Produk dengan interaksi paling sedikit:", int(np.argmin(item_frequency) + 1))
assert bought.shape == (14, 12)
assert np.all((similarity >= 0) & (similarity <= 1))
print("Jumlah transaksi yang memiliki lebih dari tiga item:", int((bought.sum(axis=1) > 3).sum()))
print("Jumlah pasangan item dengan similarity positif:", int((similarity > 0).sum()))
print("Vektor rekomendasi:", np.round(contribution, 3).tolist())
print("Produk rekomendasi teratas:", int(suggestions[0] + 1))
print("Jumlah nilai rating sintetis:", int(score_table.size))
print("Rentang rating sintetis:", int(score_table.min()), "sampai", int(score_table.max()))
print("Jumlah pengguna dengan riwayat kosong:", int((bought.sum(axis=1) == 0).sum()))
print("Rata-rata item per keranjang:", round(float(bought.sum(axis=1).mean()), 2))
print("Skor maksimal rekomendasi:", round(float(contribution.max()), 3))
print("Skor minimal rekomendasi:", round(float(contribution.min()), 3))
print("Panjang daftar rekomendasi:", len(suggestions))
print("Semua skor similarity berada pada rentang valid:", bool(np.all((similarity >= 0) & (similarity <= 1))))

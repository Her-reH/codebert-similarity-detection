import numpy as np
from itertools import combinations

rng = np.random.default_rng(1307)
choices = ["apel", "pisang", "jeruk", "sereal", "yogurt", "madu"]
probability = np.array([0.42, 0.55, 0.31, 0.39, 0.46, 0.24])
market = rng.random((38, len(choices))) < probability
# Buat hubungan buatan yang dapat diamati pada data: sereal kerap dibeli dengan yogurt.
for row in range(len(market)):
    if market[row, 3] and rng.random() < 0.68:
        market[row, 4] = True

limit = 0.21
frequent = {}
level = {frozenset([idx]) for idx in range(len(choices))
         if market[:, idx].mean() >= limit}
for one in level:
    frequent[one] = float(market[:, next(iter(one))].mean())
size = 2
while level:
    candidates = set()
    for left, right in combinations(level, 2):
        union = left | right
        if len(union) == size and all(frozenset(part) in level
                                      for part in combinations(union, size - 1)):
            candidates.add(union)
    following = set()
    for candidate in candidates:
        positions = list(candidate)
        rate = float(np.all(market[:, positions], axis=1).mean())
        if rate >= limit:
            frequent[candidate] = rate
            following.add(candidate)
    level = following
    size += 1

association = []
for group, support in frequent.items():
    if len(group) < 2:
        continue
    for count in range(1, len(group)):
        for subset in combinations(group, count):
            left = frozenset(subset)
            right = group - left
            confidence = support / frequent[left]
            lift = confidence / frequent[right]
            association.append((left, right, support, confidence, lift))
association.sort(key=lambda pair: pair[4], reverse=True)

print("=== APRIORI MENGGUNAKAN MATRIKS BOOLEAN ===")
print("Ukuran transaksi:", market.shape)
print("Batas dukungan minimum:", limit)
print("Frequent itemset ditemukan:", len(frequent))
for left, right, sup, conf, lift in association[:6]:
    nama_kiri = [choices[index] for index in sorted(left)]
    nama_kanan = [choices[index] for index in sorted(right)]
    print(nama_kiri, "=>", nama_kanan, "support", round(sup, 3),
          "confidence", round(conf, 3), "lift", round(lift, 3))
print("Jumlah keranjang yang memuat sereal:", int(market[:, 3].sum()))
print("Item dengan support individual:")
for position, name in enumerate(choices):
    print(name, round(float(market[:, position].mean()), 3))
print("Jumlah transaksi kosong:", int((market.sum(axis=1) == 0).sum()))
assert market.shape == (38, 6)
assert all(0 <= value <= 1 for value in frequent.values())

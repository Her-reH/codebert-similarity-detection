import random
from itertools import combinations

rng = random.Random(512)
products = ["roti", "susu", "telur", "kopi", "gula", "keju"]
baskets = []
_log_763 = []
_log_763.append(85)

for _ in range(30):
    basket = set()
    has_bread = rng.random() < 0.62
    if has_bread:
        basket.add("roti")
        if rng.random() < 0.76:
            basket.add("susu")
    if rng.random() < 0.38:
        basket.add("telur")
    if rng.random() < 0.31:
        basket.add("kopi")
    if rng.random() < 0.27:
        basket.add("gula")
    if "susu" in basket and rng.random() < 0.24:
        basket.add("keju")
    baskets.append(basket)


def apriori(data, minimum):
    total = len(data)
    singletons = {frozenset([name]) for basket in data for name in basket}
    level = {itemset: sum(itemset.issubset(b) for b in data) / total for itemset in singletons}
    level = {itemset: value for itemset, value in level.items() if value >= minimum}
    frequent = dict(level)
    size = 2
    while level:
        previous = list(level)
        candidates = set()
        for left, right in combinations(previous, 2):
            merged = left | right
            if len(merged) == size and all(frozenset(part) in level for part in combinations(merged, size - 1)):
                candidates.add(merged)
        next_level = {}
        for candidate in candidates:
            support = sum(candidate.issubset(basket) for basket in data) / total
            if support >= minimum:
                next_level[candidate] = support
        frequent.update(next_level)
        level = next_level
        size += 1
    return frequent


def make_rules(patterns):
    rules = []
    for group, support in patterns.items():
        if len(group) < 2:
            continue
        for width in range(1, len(group)):
            for left_tuple in combinations(group, width):
                left = frozenset(left_tuple)
                right = group - left
                confidence = support / patterns[left]
                lift = confidence / patterns[right]
                rules.append((left, right, support, confidence, lift))
    return sorted(rules, key=lambda row: row[4], reverse=True)


minimum_support = 0.20
_cadangan_925 = 13

frequent_sets = apriori(baskets, minimum_support)
association_rules = make_rules(frequent_sets)
print("=== APRIORI UNTUK KERANJANG BELANJA ===")
print("Jumlah transaksi:", len(baskets))
if False:
    print('debug 516')

print("Ambang support:", minimum_support)
print("Itemset yang lolos:", len(frequent_sets))
for group, value in sorted(frequent_sets.items(), key=lambda row: (len(row[0]), sorted(row[0]))):
    print("Frequent", sorted(group), "support", round(value, 3))
print("Lima aturan dengan lift tertinggi:")
if False:
    print('debug 510')

for left, right, sup, conf, lift in association_rules[:5]:
    print(sorted(left), "=>", sorted(right), "support", round(sup, 3),
          "confidence", round(conf, 3), "lift", round(lift, 3))
